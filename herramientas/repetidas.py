#!/usr/bin/env python3
"""Detecta preguntas repetidas entre bancos (y dentro de un mismo banco).

Dos preguntas son "la misma" si el enunciado y las opciones se parecen mucho, aunque cambie la
redacción, el orden de las opciones o haya errores de OCR. Las variantes (mismo enunciado con
opciones distintas) no se borran, pero también cuentan como tema que se repite.

  python3 herramientas/repetidas.py           # informe: cuántas hay y ejemplos dudosos
"""
import json, os, re, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)

UMBRAL_ENUNCIADO = 0.72   # parecido mínimo del enunciado (Jaccard de palabras)
UMBRAL_OPCIONES = 0.55    # parecido mínimo de las opciones para considerarla la misma pregunta
VACIAS = set('''que del los las una por con para como cual cuál mas más este esta son sus ser
según segun entre sobre todo todas todos excepto incorrecta correcta siguiente siguientes
paciente años anos'''.split())


def palabras(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return {w for w in re.findall(r'[a-z0-9]+', s) if len(w) > 2 and w not in VACIAS}


NEGATIVA = re.compile(r'\b(excepto|salvo|incorrect[ao]s?|fals[ao]s?|no (es|corresponde|se|son|debe|constituye|incluye))\b', re.I)


def negativa(q):
    """'¿Cuál es correcta?' y '¿Cuál NO es correcta / EXCEPTO?' tienen respuestas opuestas."""
    return bool(NEGATIVA.search(unicodedata.normalize('NFC', q['stem'])))


def jaccard(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def opciones(q):
    return set().union(*(palabras(o) for o in q['opts'])) if q['opts'] else set()


GENERICAS = set('''afirmaciones afirmacion verdadera verdadero verdaderas cierta cierto ciertas respecto
describe mejor opciones presenta presento acude consulta frecuente frecuentemente comun comunes
usual habitual siguiente hombre mujer varon'''.split())


def respuesta(q):
    """Palabras de la opción correcta (y el texto entero normalizado, para respuestas cortas como '20:1')."""
    a = q.get('ans')
    if not (isinstance(a, int) and 0 <= a < len(q['opts'])):
        return set()
    t = unicodedata.normalize('NFKD', q['opts'][a].lower())
    t = ''.join(c for c in t if not unicodedata.combining(c))
    return palabras(q['opts'][a]) | {'=' + re.sub(r'[^a-z0-9:]+', '', t)}


def grupos(bancos, suelto=False):
    """bancos: lista de (id, [preguntas]) en orden de prioridad.
    suelto=True: comparación más amplia (traducciones distintas de la misma pregunta, enunciados cortos),
    pensada para las preguntas que ya salen en la app.
    Devuelve una lista de grupos; cada grupo es una lista de (banco, índice, tipo), donde tipo es
    'misma' o 'variante' respecto del primero del grupo, que es el que se conserva."""
    items = []
    for bid, qs in bancos:
        for i, q in enumerate(qs):
            e = palabras(q['stem'])
            if suelto:
                e = e - GENERICAS
            items.append((bid, i, e, opciones(q), negativa(q), respuesta(q) if suelto else set()))
    # índice invertido: solo se comparan preguntas que comparten palabras poco frecuentes
    # (empates ordenados por la palabra, para que el resultado sea igual en cada ejecución)
    frec = {}
    for _, _, e, _, _, _ in items:
        for w in e:
            frec[w] = frec.get(w, 0) + 1
    indice = {}
    for n, (_, _, e, _, _, _) in enumerate(items):
        for w in sorted(e, key=lambda w: (frec[w], w))[:6]:
            indice.setdefault(w, []).append(n)
    padre = list(range(len(items)))
    tipo = {}

    def raiz(x):
        while padre[x] != x:
            padre[x] = padre[padre[x]]; x = padre[x]
        return x
    umbral = 0.6 if suelto else UMBRAL_ENUNCIADO
    for n, (_, _, e, o, neg, r) in enumerate(items):
        corto = len(e) < 4
        if corto and not (suelto and e):
            continue   # enunciado demasiado corto para comparar con seguridad
        cand = set()
        for w in sorted(e, key=lambda w: (frec[w], w))[:6]:
            cand.update(m for m in indice.get(w, []) if m < n)
        for m in sorted(cand):
            e2, o2, neg2, r2 = items[m][2], items[m][3], items[m][4], items[m][5]
            if corto or len(e2) < 4:
                # enunciado corto: solo es la misma si el enunciado coincide y las opciones son casi iguales
                if e == e2 and jaccard(o, o2) >= 0.7 and neg == neg2:
                    a, b = raiz(m), raiz(n)
                    if a != b:
                        padre[b] = a
                    tipo[n] = 'misma'
                continue
            if jaccard(e, e2) >= umbral:
                misma = neg == neg2 and (jaccard(o, o2) >= (0.45 if suelto else UMBRAL_OPCIONES)
                                         or (suelto and r and r2 and (jaccard(r, r2) >= 0.6 or bool({x for x in r if x[0] == '='} & r2))))
                a, b = raiz(m), raiz(n)
                if a != b:
                    padre[b] = a
                tipo[n] = 'misma' if misma or tipo.get(n) == 'misma' else tipo.get(n, 'variante')
    salida = {}
    for n in range(len(items)):
        salida.setdefault(raiz(n), []).append(n)
    res = []
    for r, ns in salida.items():
        if len(ns) > 1:
            ns.sort()
            res.append([(items[n][0], items[n][1], 'base' if k == 0 else tipo.get(n, 'variante')) for k, n in enumerate(ns)])
    return res


def cargar_todo():
    cfg = json.load(open(os.path.join(RAIZ, 'bancos.json'), encoding='utf8'))
    bancos = []
    for b in cfg['bancos']:
        if b['tipo'] == 'html':
            s = open(os.path.join(RAIZ, 'docs', 'bancos', b['id'], 'index.html'), encoding='utf8').read()
            m = re.search(r'const Q = (\[.*?\]);\n', s, re.S)
            qs = json.loads(m.group(1)) if m else []
        else:
            qs = json.load(open(os.path.join(RAIZ, 'docs', 'datos', b['id'] + '.json'), encoding='utf8'))['preguntas']
        bancos.append((b['id'], qs))
    return bancos


if __name__ == '__main__':
    bancos = cargar_todo()
    porid = dict(bancos)
    gs = grupos(bancos)
    mismas = sum(1 for g in gs for x in g if x[2] == 'misma')
    var = sum(1 for g in gs for x in g if x[2] == 'variante')
    print(f'{len(gs)} grupos de preguntas repetidas · {mismas} copias sobrantes · {var} variantes')
    for g in gs[:int(sys.argv[1]) if len(sys.argv) > 1 else 6]:
        print('---')
        for bid, i, t in g:
            q = porid[bid][i]
            print(f'  [{t}] {bid}: {q["stem"][:110]} | {" / ".join(o[:25] for o in q["opts"])[:110]}')
