# Familias de antibióticos: grupo BETALACTÁMICOS (penicilinas, cefalosporinas, carbapenémicos, aztreonam, alergia cruzada).
# Cada bloque lleva su fuente (página impresa y, entre paréntesis, página del pdf).
# Lo que las fuentes no dicen NO se pone (por eso hay bloques más cortos en algunas familias).
S = 'Sabiston 21.ª ed.'
A = 'de Virgilio, ABSITE 3.ª ed.'

T1012 = f'{S}, cap. 10, tabla 10.12 (Bratzler, ASHP 2013, PMID 23327981), p. 209-211 (pdf 233-235)'
W17 = 'WSES 2017, guía de infecciones intraabdominales (Sartelli, World J Emerg Surg, PMID 28702076, PMC5504840)'
CHA = 'Chaudhry, Veve, Wagner. Cephalosporins: side chains and β-lactam cross-reactivity (Pharmacy 2019, PMID 31362351, PMC6789778)'
DAL = 'Drug allergy (Allergy Asthma Clin Immunol 2018, PMID 30275849, PMC6157123)'
ANT = 'Antibiotics: conventional therapy and natural compounds, revisión farmaco-toxicológica (Antibiotics 2021, PMID 33917092, PMC8067816)'
CRE = 'Sheu et al., CRE: opciones terapéuticas (Front Microbiol 2019, PMID 30761114, PMC6363665)'
AL = 'Children’s of Alabama, «Antimicrobial Overview» (tabla de espectro, 2018)'
SP = 'StatPearls, NCBI Bookshelf (solo se leyó el resumen que muestra el buscador; la página completa pide verificación anti-robot)'

TEMAS = [
 # ------------------------------------------------------------------ 1
 {'id': 'penicilinas', 'titulo': 'Penicilinas (penicilina G, antiestafilocócicas, aminopenicilinas)', 'bloques': [
  {'tipo': 'p', 'texto': 'Las **penicilinas** son antibióticos **β-lactámicos**: bloquean el **último paso de la construcción de la pared de la bacteria** al unirse a las transpeptidasas (las "proteínas fijadoras de penicilina"). Según Sabiston, el grupo incluye **penicilina G, penicilina V, ampicilina, amoxicilina, nafcilina y piperacilina**.',
   'fuente': f'{A}, cap. 31, p. 405 (pdf 433); {S}, cap. 72, p. 2030 (pdf 2054)'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '**Penicilina G:** estreptococos, enterococo, anaerobios grampositivos y *Treponema* (sífilis).',
    '**Oxacilina / nafcilina:** *S. aureus* **sensible** (MSSA) y estreptococos.',
    '**Penicilina G benzatínica:** es la que se usa en la **sífilis primaria o secundaria** (dosis única intramuscular).',
    '**Penicilina** en la **actinomicosis** (*Actinomyces*, abscesos con "gránulos de azufre", cara y cuello): el tratamiento óptimo es **penicilina + drenaje quirúrgico**, no solo antibiótico.',
    '**Penicilina a dosis altas** en la **colecistitis enfisematosa**, donde hay que cubrir *Clostridium perfringens*.',
    '**Ampicilina** cubre **enterococo sensible a ampicilina**: la guía WSES la agrega (2 g cada 6 h) cuando hay riesgo de enterococo y el paciente no recibe piperacilina-tazobactam ni imipenem.',
    '**Amoxicilina** sola se usa en la **profilaxis dental de endocarditis**. En cirugía, casi siempre va **con clavulanato** (ver el tema siguiente).'],
   'fuente': f'{AL}; {S}, cap. 53, p. 1416 (pdf 1440); {A}, p. 354 (pdf 382) y p. 30 (pdf 58); {W17}; {S}, cap. 14, tabla 14.5, p. 330 (pdf 354)'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    '**Penicilina G:** no cubre *S. aureus* (estafilococo) ni gramnegativos.',
    '**Oxacilina / nafcilina (antiestafilocócicas):** no cubren **MRSA**, **enterococo**, *Listeria* ni gramnegativos.',
    '**Ampicilina / amoxicilina solas:** no cubren gramnegativos complejos; con un **inhibidor de β-lactamasa** aumenta la cobertura.',
    'Sabiston avisa que la **resistencia de *E. coli* a la ampicilina-sulbactam crece**, por lo que hay que revisar la sensibilidad del hospital antes de usarla.'],
   'fuente': f'{AL}; {T1012}, nota h (p. 211, pdf 235)'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    'En la **tabla de profilaxis quirúrgica** de Sabiston **no aparece** penicilina simple: dominan cefazolina, cefoxitina y ampicilina-sulbactam.',
    '**Sífilis anorrectal** (penicilina G benzatínica), **actinomicosis** y **colecistitis enfisematosa** (penicilina en dosis altas): ver arriba.',
    '**Mordeduras:** la combinación **amoxicilina-clavulanato** es antibiótico de primera línea aceptable (ver el tema siguiente).',
    'Para el tratamiento de la infección intraabdominal y de la apendicitis, ver **Tratamiento** en la app.'],
   'fuente': f'{T1012}; {S}, cap. 21, p. 511 (pdf 535); {S}, cap. 53, p. 1416 (pdf 1440); {A}, p. 354 (pdf 382)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    '**Alergia** (la más importante): fiebre por fármaco, **rash** (desde manchas hasta síndrome de Stevens-Johnson) y **anafilaxia**. Ver el tema "Alergia cruzada".',
    '**Neurotoxicidad:** las penicilinas (penicilina G, piperacilina, ampicilina, amoxicilina) pueden dar confusión, desorientación, **convulsiones** y encefalopatía.',
    '**Nefritis intersticial aguda:** se asocia sobre todo a **nafcilina** y meticilina (fiebre, rash y eosinófilos en la orina).',
    '**Hígado:** las penicilinas pueden dar hepatitis; **oxacilina** es de las más frecuentes.',
    '**Sangre:** los β-lactámicos pueden causar leucopenia, trombocitopenia y **anemia hemolítica autoinmune**.',
    '**Diarrea por *C. difficile*:** aparece tras β-lactámicos (cambian la flora del colon).'],
   'fuente': f'{ANT}; {S}, cap. 72, p. 2030 (pdf 2054)'},
  {'tipo': 'perla', 'texto': 'Para sífilis en el **recto o ano**, la respuesta es **penicilina G benzatínica** intramuscular; si el paciente es alérgico, Sabiston menciona **doxiciclina o tetraciclina** (y quizás ceftriaxona).',
   'fuente': f'{S}, cap. 53, p. 1416 (pdf 1440)'},
  {'tipo': 'qa', 'items': [
    ['¿Cómo actúan las penicilinas?', 'Se unen a las **transpeptidasas (proteínas fijadoras de penicilina)** y bloquean el **último paso de la síntesis de la pared bacteriana**.'],
    ['¿Qué antibiótico se usa en la sífilis primaria o secundaria?', '**Penicilina G benzatínica** intramuscular en dosis única.'],
    ['Paciente con abscesos de cara y cuello y "gránulos de azufre": ¿qué le das?', '**Penicilina + drenaje quirúrgico** (actinomicosis).'],
    ['¿Qué efecto adverso renal se asocia a nafcilina?', '**Nefritis intersticial aguda** (fiebre, rash, eosinófilos en orina).'],
    ['¿Qué efecto neurológico pueden dar las penicilinas?', '**Neurotoxicidad:** confusión, **convulsiones**, encefalopatía.']],
   'fuente': f'{A}, p. 405 (pdf 433), p. 354 (pdf 382); {S}, cap. 53, p. 1416 (pdf 1440); {ANT}'},
 ]},

 # ------------------------------------------------------------------ 2
 {'id': 'penicilinas-inhibidor', 'titulo': 'Penicilinas + inhibidor de betalactamasa (amoxicilina-clavulánico, ampicilina-sulbactam, piperacilina-tazobactam)', 'bloques': [
  {'tipo': 'p', 'texto': 'Muchas bacterias fabrican **β-lactamasas**, enzimas que **destruyen** la penicilina. El **clavulanato, el sulbactam y el tazobactam** se pegan a esas enzimas y las bloquean; por eso se **combinan** con una penicilina para que funcione mejor. Ejemplos: **piperacilina-tazobactam** y **amoxicilina-ácido clavulánico**.',
   'fuente': f'{A}, p. 405 (pdf 433)'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    'Las combinaciones β-lactámico + inhibidor tienen actividad contra **grampositivos, gramnegativos y anaerobios**.',
    '**Piperacilina-tazobactam** tiene además efecto **antipseudomonas** y cubre anaerobios: por eso es opción en infección intraabdominal **grave**. También es activa contra **enterococo sensible a ampicilina**.',
    '**Amoxicilina-clavulánico** sigue siendo opción en la infección intraabdominal **comunitaria leve**, y es **antibiótico de primera línea aceptable en mordeduras**.',
    '**Ampicilina-sulbactam** es opción de profilaxis en cirugía biliar, torácica, colorrectal e histerectomía.'],
   'fuente': f'{W17}; {S}, cap. 21, p. 511 (pdf 535); {T1012}'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre / dónde falla', 'items': [
    '**Piperacilina-tazobactam en infecciones por BLEE** (enterobacterias productoras de β-lactamasas de espectro extendido): su uso es **controvertido** según la guía WSES.',
    '**Ampicilina-sulbactam:** *E. coli* es cada vez más resistente; Sabiston pide **revisar la sensibilidad local** antes de usarla.',
    'Frente a las **carbapenemasas** (enterobacterias resistentes a carbapenémicos), las **penicilinas quedan inactivadas**: ver "Carbapenémicos".'],
   'fuente': f'{W17}; {T1012}, nota h (pdf 235); {S}, cap. 11, p. 234 (pdf 258)'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Profilaxis:** ampicilina-sulbactam en cirugía **biliar, torácica no cardíaca, colorrectal e histerectomía**. **Piperacilina-tazobactam** en **trasplante de hígado** (ver **Profilaxis**).',
    '**Infección intraabdominal:** amoxicilina-clavulánico (leve, comunitaria) y piperacilina-tazobactam (grave u hospitalaria). Ver **Tratamiento** en la app.',
    '**Mordeduras:** amoxicilina-clavulánico.'],
   'fuente': f'{T1012}; {W17}; {S}, cap. 21, p. 511 (pdf 535)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    'Los de las penicilinas: **alergia**, **neurotoxicidad (convulsiones)**, alteraciones de la **sangre**, hígado y **diarrea por *C. difficile***.',
    'Amoxicilina/ampicilina con inhibidor: **diarrea**. Piperacilina-tazobactam: **neutropenia** (baja de neutrófilos).'],
   'fuente': f'{ANT}; {AL}'},
  {'tipo': 'perla', 'texto': 'La **piperacilina-tazobactam** es el "todo en uno" de la infección intraabdominal grave: cubre **gramnegativos, anaerobios, *Pseudomonas* y enterococo sensible a ampicilina**. Lo que **no** resuelve bien son las **BLEE**.',
   'fuente': f'{W17}'},
  {'tipo': 'qa', 'items': [
    ['¿Para qué sirve el tazobactam, el sulbactam o el clavulanato?', 'Bloquean las **β-lactamasas** (enzimas que destruyen la penicilina).'],
    ['¿Qué β-lactámico + inhibidor tiene efecto antipseudomonas y anaerobios?', '**Piperacilina-tazobactam.**'],
    ['¿Qué antibiótico es primera línea aceptable en una mordedura?', '**Amoxicilina-clavulánico.**'],
    ['¿Qué debes revisar antes de usar ampicilina-sulbactam como profilaxis?', 'La **sensibilidad de *E. coli*** en tu hospital (la resistencia está aumentando).'],
    ['¿La piperacilina-tazobactam es de elección en una infección por BLEE?', 'No: su uso es **controvertido**; en riesgo de BLEE se prefiere carbapenémico (ver Tratamiento).']],
   'fuente': f'{A}, p. 405 (pdf 433); {W17}; {T1012}, nota h; {S}, cap. 21, p. 511 (pdf 535)'},
 ]},

 # ------------------------------------------------------------------ 3
 {'id': 'cefalosporinas', 'titulo': 'Cefalosporinas por generación', 'bloques': [
  {'tipo': 'p', 'texto': 'Las **cefalosporinas** actúan igual que las penicilinas (bloquean la pared bacteriana) pero **resisten mejor** a las β-lactamasas. Según Sabiston, se clasifican en **cinco generaciones** de acuerdo con su espectro contra grampositivos y gramnegativos.',
   'fuente': f'{A}, p. 405 (pdf 433); {S}, cap. 72, p. 2030 (pdf 2054)'},
  {'tipo': 'tabla', 'titulo': 'Por generación (solo lo que dicen las fuentes)', 'cols': ['Generación y ejemplos', 'Qué cubre', 'Uso típico en cirugía'], 'filas': [
    ['**1.ª:** cefazolina', '*S. aureus* **sensible** (MSSA), **estreptococos** y gramnegativos **simples**. **No** cubre MRSA ni gramnegativos complejos. En cirugía abdominal se debe **añadir metronidazol** si hay que cubrir anaerobios.', '**Profilaxis de primera elección** en la mayoría de operaciones (hernia, vascular, ortopedia, cardiaca, gastroduodenal). Con **metronidazol** en apendicitis y colon.'],
    ['**2.ª:** cefuroxima. **Cefamicinas:** cefoxitina, cefotetán', 'Cefoxitina y cefotetán se usan **solas** en profilaxis de colon y apendicitis; la cefazolina en cambio necesita metronidazol.', 'Profilaxis de **apendicitis, colon, histerectomía, intestino delgado con obstrucción**. Cefuroxima: cirugía **cardiaca** y de cabeza y cuello.'],
    ['**3.ª:** ceftriaxona, cefotaxima, ceftazidima', 'Con **metronidazol** sirven en infección intraabdominal **leve**. **Ceftazidima** (y cefoperazona) tienen actividad **antipseudomonas**.', '**Colecistitis aguda e infección biliar** (ceftriaxona). Infección intraabdominal comunitaria leve (con metronidazol).'],
    ['**4.ª:** cefepima', '**Más amplia** que la 3.ª generación y eficaz contra gérmenes con **AmpC**. **No cubre anaerobios**: va con metronidazol.', 'Infección intraabdominal comunitaria **grave** (con metronidazol).'],
    ['**5.ª:** ceftarolina', 'La única cefalosporina que cubre **MRSA**. **No** cubre *Pseudomonas*.', 'Infección de **piel y partes blandas** (no se usa para bacteriemia).']],
   'fuente': f'{S}, cap. 10, tabla 10.12 y notas k, n, p. 209-211 (pdf 233-235); {S}, cap. 72, p. 2030 (pdf 2054); {W17}; {A}, p. 402 (pdf 430); 5.ª generación = ceftarolina según {SP}: Cephalosporins, NBK551517; espectro de cefazolina y ceftarolina: {AL}'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    '**Anaerobios:** la **cefazolina no tiene cobertura anaerobia adecuada** para una colectomía, y la **cefepima tampoco**. Las cefalosporinas de 3.ª generación (ceftriaxona, cefotaxima) se **combinan con metronidazol** en la infección intraabdominal.',
    '**Pseudomonas:** entre las de 3.ª generación, solo **ceftazidima** (y cefoperazona) la cubren; ceftriaxona y cefotaxima no figuran como antipseudomonas.',
    '**BLEE y carbapenemasas:** las enterobacterias con **carbapenemasas** inactivan las cefalosporinas. En riesgo de BLEE (antibiótico previo, sobre todo **cefalosporina de 3.ª generación o fluoroquinolona**) se pasa a ertapenem.',
    'Como grupo, las cefalosporinas **no cubren enterococo ni MRSA** (la excepción para MRSA es la **ceftarolina**). Para MRSA colonizado en profilaxis, Sabiston indica **añadir una dosis de vancomicina**.'],
   'fuente': f'{A}, p. 402 (pdf 430); {W17}; {S}, cap. 11, p. 234 (pdf 258); {T1012}, nota b; {AL}'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Profilaxis quirúrgica:** cefazolina (casi todo), cefoxitina o cefotetán (apendicitis, colon), cefuroxima (cardiaca, cabeza y cuello). Ver **Profilaxis** en la app.',
    '**Ceftriaxona** en profilaxis: Sabiston la limita a la **colecistitis aguda o infección biliar**; **no** debe usarse en colecistectomía por cólico biliar sin infección.',
    '**Infección intraabdominal:** ceftriaxona o cefotaxima + metronidazol (leve), cefepima + metronidazol (grave). Ver **Tratamiento** en la app.',
    'Si hay **más resistencia** a cefalosporinas de 1.ª y 2.ª generación en gramnegativos de infecciones del sitio quirúrgico, puede ser preferible **una dosis de ceftriaxona + metronidazol** antes que usar carbapenémicos en todos.'],
   'fuente': f'{T1012}, notas k y n (pdf 235); {W17}; {S}, cap. 11, p. 229 (pdf 253)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    '**Alergia:** rash maculopapular y fiebre por fármaco son lo más frecuente; la urticaria es menos frecuente y la **anafilaxia es rara**. Ver "Alergia cruzada".',
    '**Neurotoxicidad:** los de mayor riesgo son **cefazolina, ceftazidima, cefoperazona y cefepima** (letargia, encefalopatía, mioclonías, **convulsiones**, estado epiléptico no convulsivo).',
    '**Diarrea por *C. difficile*:** aparece tras β-lactámicos.',
    '**Sangre:** leucopenia, trombocitopenia y **anemia hemolítica** (β-lactámicos).',
    'Los factores de riesgo de infección por *C. difficile* incluyen el **uso previo de antibióticos**.'],
   'fuente': f'{DAL}; {ANT}; {S}, cap. 11, p. 231 (pdf 255)'},
  {'tipo': 'perla', 'texto': 'Para **colon y apendicitis**: **cefoxitina o cefotetán** van solas; **cefazolina** necesita **metronidazol** porque no cubre bien anaerobios. Y la **ceftriaxona** en profilaxis es solo para **colecistitis aguda / infección biliar**, no para cólico biliar.',
   'fuente': f'{T1012}, nota k; {A}, p. 402 (pdf 430)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué cefalosporina es la profilaxis de primera elección en la mayoría de cirugías?', '**Cefazolina** (1.ª generación).'],
    ['¿Por qué cefazolina para colectomía lleva metronidazol?', 'Porque **no tiene cobertura anaerobia adecuada**.'],
    ['¿Qué cefalosporinas de 3.ª generación cubren *Pseudomonas*?', '**Ceftazidima** (y cefoperazona).'],
    ['¿Cefepima necesita metronidazol?', '**Sí**, porque no cubre anaerobios.'],
    ['¿Cuándo se acepta ceftriaxona en profilaxis de colecistectomía?', 'Solo si hay **colecistitis aguda o infección biliar**, no en cólico biliar.']],
   'fuente': f'{T1012}; {A}, p. 402 (pdf 430); {W17}'},
 ]},

 # ------------------------------------------------------------------ 4
 {'id': 'carbapenems', 'titulo': 'Carbapenémicos (ertapenem, meropenem, imipenem) y resistencia', 'bloques': [
  {'tipo': 'p', 'texto': 'Los **carbapenémicos** son β-lactámicos de **espectro muy amplio**: cubren grampositivos y gramnegativos, **aerobios y anaerobios** (excepto cocos grampositivos multirresistentes). Se han usado como **última línea** contra enterobacterias multirresistentes, incluidas las productoras de BLEE.',
   'fuente': f'{W17}; {S}, cap. 11, p. 234 (pdf 258)'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '**Grupo 1 (ertapenem):** activo contra **BLEE**.',
    '**Grupo 2 (imipenem-cilastatina, meropenem, doripenem):** además cubren los **bacilos gramnegativos no fermentadores**.',
    '**Imipenem** es más activo contra **enterococo sensible a ampicilina** que ertapenem, meropenem o doripenem.',
    '**Ertapenem** es opción de **profilaxis colorrectal**.'],
   'fuente': f'{W17}; {T1012}'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    '**Ertapenem NO cubre *Pseudomonas aeruginosa* ni *Enterococcus*.** Por eso, en infección **hospitalaria** o con riesgo de *Pseudomonas*, se usa meropenem o imipenem.',
    'La fuente **no nombra *Acinetobacter***; solo dice que el **grupo 2** (no el ertapenem) cubre los **bacilos gramnegativos no fermentadores**.',
    '**Cocos grampositivos multirresistentes** quedan fuera.',
    '**Enterobacterias resistentes a carbapenémicos (ERC):** producen **carbapenemasas**, enzimas que **inactivan carbapenémicos, cefalosporinas, penicilinas y aztreonam**.'],
   'fuente': f'{W17}; {S}, cap. 11, p. 234 (pdf 258)'},
  {'tipo': 'lista', 'titulo': 'ERC y carbapenemasas (Sabiston)', 'items': [
    'Las ERC causan el **6,6%** de las unas **140.000 infecciones por enterobacterias asociadas a la atención de salud** que hay al año en EE. UU. (*Klebsiella* 5,6%, *E. coli* 1,3%).',
    'Mortalidad: **hasta el 50%** de las bacteriemias por ERC terminan en muerte.',
    '**Contagio:** contacto directo, sobre todo por las **manos del personal**, y superficies. Los colonizados son el reservorio.',
    '**Riesgo:** enfermedad crítica, inmunodepresión, UCI, **antibióticos de amplio espectro**, ventilación mecánica, sondas urinarias y vías centrales.',
    '**Tratamiento:** sin estudios aleatorizados; se consideran carbapenémicos, tigeciclina, polimixina B, colistina, fosfomicina y aminoglucósidos. La mejor estrategia es **combinar dos o más** fármacos activos: mortalidad **18,3-27,4%** con combinación frente a **38,7-49,1%** con un solo fármaco.',
    'Tipos de carbapenemasa: **KPC** (clase A), **metalo-β-lactamasas NDM, VIM, IMP** (clase B) y **OXA-48** (clase D). **Ceftazidima-avibactam** no actúa contra las metalo-β-lactamasas; **aztreonam** sí resiste a ellas (ver "Monobactámicos").'],
   'fuente': f'{S}, cap. 11, p. 234 (pdf 258); {CRE}'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Ertapenem:** infección intraabdominal con **riesgo de BLEE**; también profilaxis colorrectal. **Meropenem o imipenem:** infección **grave u hospitalaria**. Ver **Tratamiento**.',
    'La guía WSES pide **limitar** su uso para **no perder** su actividad (preservar los carbapenémicos).',
    'En profilaxis, si hay resistencia a cefalosporinas de 1.ª y 2.ª generación, una dosis de **ceftriaxona + metronidazol** puede ser preferible al **uso universal de carbapenémicos**.'],
   'fuente': f'{W17}; {T1012}, nota n (pdf 235)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    'Tienen el riesgo general de los β-lactámicos (alergia, sangre). Se informa que el **meropenem rara vez** produce diarrea por *C. difficile*.',
    '**Imipenem:** riesgo de **convulsiones**.'],
   'fuente': f'{ANT}; {AL}'},
  {'tipo': 'perla', 'texto': '**Ertapenem = "carbapenémico sin *Pseudomonas* ni enterococo".** Para *Pseudomonas* o no fermentadores se necesita **meropenem o imipenem**. Y ante una **ERC**, pensar en **tratamiento combinado**.',
   'fuente': f'{W17}; {S}, cap. 11, p. 234 (pdf 258)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué dos gérmenes NO cubre el ertapenem?', '***Pseudomonas aeruginosa* y *Enterococcus*.**'],
    ['¿Qué carbapenémicos cubren los no fermentadores?', '**Imipenem, meropenem y doripenem** (grupo 2).'],
    ['¿Qué hacen las carbapenemasas?', 'Inactivan **carbapenémicos, cefalosporinas, penicilinas y aztreonam**.'],
    ['¿Qué pacientes tienen más riesgo de ERC?', 'Críticos, en UCI, con **antibióticos de amplio espectro**, ventilación, sondas y vías centrales.'],
    ['¿Cómo se trata una ERC?', 'Mejor con **combinación** de dos o más fármacos activos (menos mortalidad que un solo fármaco).']],
   'fuente': f'{W17}; {S}, cap. 11, p. 234 (pdf 258)'},
 ]},

 # ------------------------------------------------------------------ 5
 {'id': 'aztreonam', 'titulo': 'Monobactámicos (aztreonam)', 'bloques': [
  {'tipo': 'p', 'texto': 'El **aztreonam** es el único **monobactámico** de uso común: un β-lactámico de anillo simple. Según el resumen de StatPearls, actúa **solo contra bacterias gramnegativas aerobias**, sin cubrir grampositivos ni anaerobios.',
   'fuente': f'{CHA}; {SP}: Beta-Lactam Antibiotics, NBK545311'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '**Gramnegativos aerobios** (ver arriba).',
    '**Resiste a las metalo-β-lactamasas** (NDM, VIM, IMP): por eso se propone **ceftazidima-avibactam + aztreonam** en infecciones por bacterias con MBL que además producen BLEE o AmpC.'],
   'fuente': f'{SP}: Beta-Lactam Antibiotics, NBK545311; {CRE}'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    '**Grampositivos y anaerobios** (según el resumen de StatPearls). Por eso en las tablas de profilaxis va **junto con clindamicina o vancomicina**, no solo.',
    '**Es hidrolizado** por muchas β-lactamasas (BLEE, AmpC) y por las **carbapenemasas** de las ERC.'],
   'fuente': f'{SP}: Beta-Lactam Antibiotics, NBK545311; {T1012}; {S}, cap. 11, p. 234 (pdf 258); {CRE}'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Alternativa de profilaxis en alérgicos a β-lactámicos:** cirugía gastroduodenal, biliar, de intestino delgado, colorrectal, histerectomía, trasplante y otros. Siempre en la forma "**clindamicina o vancomicina + (aminoglucósido o aztreonam o fluoroquinolona)**". Ver **Profilaxis** en la app.',
    '**Apendicitis no complicada, alérgico:** clindamicina + aminoglucósido o aztreonam o fluoroquinolona.'],
   'fuente': f'{T1012}'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    'El **riesgo propio** que destacan las fuentes es la **alergia cruzada con ceftazidima**: comparten la **misma cadena lateral**; un paciente con anafilaxia a ceftazidima puede reaccionar al aztreonam.',
    'Con **penicilina** no se ha visto reactividad cruzada importante (ver "Alergia cruzada").'],
   'fuente': f'{CHA}; {DAL}'},
  {'tipo': 'perla', 'texto': '**Aztreonam** es la salida cuando el paciente es **muy alérgico a β-lactámicos** y necesitas cubrir **gramnegativos**. Solo hay que tener cuidado si la alergia fue a **ceftazidima** (misma cadena lateral).',
   'fuente': f'{DAL}; {CHA}'},
  {'tipo': 'qa', 'items': [
    ['¿Qué cubre el aztreonam?', '**Solo gramnegativos aerobios**; no grampositivos ni anaerobios.'],
    ['¿Con qué se acompaña en la profilaxis de un alérgico?', 'Con **clindamicina o vancomicina** (para grampositivos).'],
    ['¿Con qué antibiótico comparte cadena lateral?', 'Con **ceftazidima**: puede haber alergia cruzada.'],
    ['¿Las carbapenemasas lo inactivan?', 'Sí, las de las ERC; pero las **metalo-β-lactamasas** no lo hidrolizan.']],
   'fuente': f'{T1012}; {CHA}; {CRE}; {S}, cap. 11, p. 234 (pdf 258)'},
 ]},

 # ------------------------------------------------------------------ 6
 {'id': 'alergia-betalactamicos', 'titulo': 'Alergia cruzada: penicilina, cefalosporina, carbapenémico', 'bloques': [
  {'tipo': 'p', 'texto': 'La mayoría de los pacientes que dicen ser "alérgicos a la penicilina" **no lo son de verdad**. Las reacciones se parecen entre β-lactámicos por la **cadena lateral R1**, más que por el anillo β-lactámico.',
   'fuente': f'{CHA}'},
  {'tipo': 'lista', 'titulo': 'Qué tan frecuente es', 'items': [
    '**Penicilina** es la alergia a fármacos más frecuente: afecta a **cerca del 10%** de los pacientes (los que lo refieren).',
    '**Cefalosporina:** solo **1-3%** de la población refiere alergia. La literatura sugiere que el **99%** de los etiquetados como alérgicos a β-lactámicos **no tiene alergia verdadera**.',
    '**Penicilina → cefalosporina:** el dato antiguo de **10%** (aún en la etiqueta de la FDA) viene de estudios previos a 1980. Estudios nuevos dan **2-5%**; en otra lectura, **1-4%** de los alérgicos a penicilina tienen alergia verdadera a cefalosporina.',
    '**Por generación:** hay más reacciones con las de **1.ª generación** (cefalotina, cefalexina; riesgo aumentado) pero **no** con las de **2.ª ni 3.ª** (OR 1,1 y 0,5 en un metaanálisis).',
    '**Carbapenémicos:** **no hay reactividad cruzada importante** con penicilina. Reacciones a carbapenémicos en 3 de 12 pacientes (25%) con hipersensibilidad a cefalosporinas (muestra muy pequeña).',
    '**Aztreonam:** bien tolerado en alérgicos a penicilina, **salvo** si la reacción fue a **ceftazidima** (misma cadena lateral).'],
   'fuente': f'{DAL}; {CHA}'},
  {'tipo': 'lista', 'titulo': 'En cirugía (qué se vio en la práctica)', 'items': [
    '**Ortopedia:** 300 de 413 pacientes alérgicos a penicilina recibieron cefalosporina (casi todos **cefazolina**); solo **1 (0,3%)** tuvo reacción alérgica.',
    '**Intraoperatorio:** de **6.067** pacientes con alergia reportada que recibieron cefalosporina, **ninguno** tuvo reacción alérgica.',
    '**Postura cautelosa de Sabiston** (cuadro de profilaxis de endocarditis): **no usar cefalosporinas** en personas con antecedente de **anafilaxia, angioedema o urticaria** con penicilinas o ampicilina.',
    'Las **alternativas** de profilaxis en alérgicos (clindamicina, vancomicina, aztreonam, aminoglucósidos, fluoroquinolonas) están en **Profilaxis**.'],
   'fuente': f'{CHA}; {S}, cap. 14, p. 330 (pdf 354); {T1012}'},
  {'tipo': 'lista', 'titulo': 'Qué NO se debe hacer / ojo', 'items': [
    'Las fuentes difieren: **Sabiston es más conservador** (evitar cefalosporina si hubo anafilaxia, angioedema o urticaria a penicilina) y las **revisiones** muestran tasas bajas de reacción. Ante dudas, preguntar **qué reacción tuvo** el paciente y consultar con el docente o alergología.',
    'Un paciente alérgico a un antibiótico tiende a reaccionar más a **otros antibióticos** aunque no haya reactividad cruzada: no todo es "cruzado".',
    'Poner el rótulo "alérgico a penicilina" **sin detallar** la reacción lleva a usar antibióticos peores (más fracaso, más estancia, más resistencia).'],
   'fuente': f'{CHA}; {S}, cap. 14, p. 330 (pdf 354)'},
  {'tipo': 'perla', 'texto': 'Antes de decir "no cefazolina por alergia a la penicilina", **pregunta qué reacción tuvo**. La reacción cruzada es de **2-5%** o menos, y en cirugía la **cefazolina** se dio a cientos de alérgicos con **0,3%** de reacciones. Si la historia fue **anafilaxia, angioedema o urticaria**, Sabiston sí recomienda evitarla.',
   'fuente': f'{CHA}; {S}, cap. 14, p. 330 (pdf 354)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué parte de la molécula explica la reactividad cruzada penicilina–cefalosporina?', 'La **cadena lateral R1**.'],
    ['¿Qué porcentaje de reactividad cruzada penicilina–cefalosporina dan los estudios nuevos?', 'Alrededor de **2-5%** (el 10% viene de datos previos a 1980).'],
    ['¿Los carbapenémicos tienen reactividad cruzada importante con penicilina?', '**No**, según la revisión de alergia a fármacos.'],
    ['Paciente con anafilaxia a ceftazidima: ¿puedes dar aztreonam?', 'Con **cuidado**: comparten la **misma cadena lateral**.'],
    ['¿Qué dice Sabiston sobre cefalosporinas y alergia grave a penicilina?', 'No usarlas si hubo **anafilaxia, angioedema o urticaria** con penicilina o ampicilina.']],
   'fuente': f'{CHA}; {DAL}; {S}, cap. 14, p. 330 (pdf 354)'},
 ]},
]
