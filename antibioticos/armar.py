"""Junta las secciones del apartado Antibióticos en docs/datos/antibioticos.json.
   python3 antibioticos/armar.py      (luego herramientas/construir.py para el modo sin internet)"""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import importlib
import profilaxis

# Tratamiento por enfermedad: un archivo por grupo (se incluye si ya existe)
GRUPOS_TRAT = [('trat_abdomen', 'Abdomen'), ('trat_hbp', 'Hígado, vía biliar y páncreas'),
               ('trat_piel_trauma', 'Piel, partes blandas y trauma'), ('trat_otros', 'Otros cuadros')]
temas_trat = []
for mod, grupo in GRUPOS_TRAT:
    if os.path.exists(os.path.join(AQUI, mod + '.py')):
        for t in importlib.import_module(mod).TEMAS:
            temas_trat.append({**t, 'grupo': grupo})

PENDIENTES = [
 ('familias', 'Familias de antibióticos', '💊', 'Ficha de cada grupo: qué cubre, qué no cubre, para qué se usa en cirugía y sus efectos adversos.'),
 ('cobertura', 'Mapa de cobertura', '🗺️', 'Tabla de colores: qué antibiótico cubre gram positivos, gram negativos, anaerobios, MRSA, Pseudomonas y enterococo.'),
 ('especiales', 'Situaciones especiales', '⚠️', 'Alergia a la penicilina, riñón que no funciona bien, embarazo y errores frecuentes.'),
 ('practicar', 'Practicar', '🎯', 'Preguntas tipo examen, tarjetas de memoria y mini casos.'),
]
TRAT = {'id': 'tratamiento', 'titulo': 'Tratamiento por enfermedad', 'icono': '🩺',
        'resumen': 'Qué antibiótico dar, por cuánto tiempo y cuándo no hace falta, en cada cuadro de cirugía general.',
        'temas': temas_trat, 'pronto': not temas_trat}
secciones = [profilaxis.SECCION, TRAT] + [
    {'id': i, 'titulo': t, 'icono': ic, 'resumen': r, 'pronto': True, 'temas': []} for i, t, ic, r in PENDIENTES]
orden = ['familias', 'cobertura', 'profilaxis', 'tratamiento', 'especiales', 'practicar']
secciones.sort(key=lambda s: orden.index(s['id']))
datos = {'titulo': 'Antibióticos en cirugía general',
         'aviso': 'Resumen de estudio basado en Sabiston, ABSITE y guías citadas en cada bloque. No reemplaza el protocolo del hospital ni la indicación del médico tratante.',
         'secciones': secciones}
out = os.path.join(AQUI, '..', 'docs', 'datos', 'antibioticos.json')
json.dump(datos, open(out, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
n = sum(len(b.get('items', [])) or 1 for s in secciones for t in s['temas'] for b in t['bloques'])
print('antibioticos.json:', len(secciones), 'secciones,', n, 'datos')
