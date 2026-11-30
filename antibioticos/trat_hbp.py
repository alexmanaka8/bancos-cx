# Tratamiento por enfermedad: hígado, vía biliar y páncreas (HBP).
# Cada bloque lleva su fuente. Lo junta armar.py en docs/datos/antibioticos.json.
S = 'Sabiston 21.ª ed.'
A = 'de Virgilio, ABSITE 3.ª ed.'
G = 'Giménez, Cirugía 2.ª ed.'
TG18 = 'Tokyo Guidelines 2018 (Gomi et al., J Hepatobiliary Pancreat Sci 2018, PMID 29090866)'

TEMAS = [
 {'id': 'colecistitis-aguda', 'titulo': 'Colecistitis aguda', 'bloques': [
  {'tipo': 'p', 'texto': 'La **colecistitis aguda** es la inflamación de la vesícula, casi siempre por un **cálculo que tapa el conducto cístico**. La infección es un hecho **secundario** (viene después de la obstrucción), pero la mayoría de los casos se **infectan**. **Gérmenes:** sobre todo **bacilos gramnegativos aerobios** (*E. coli*, *Klebsiella*), luego **anaerobios** y **grampositivos** (estreptococos).',
   'fuente': f'{S}, p. 1500 (pdf 1524); {G}, p. 485 (pdf 519)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    'Se empieza **por vía endovenosa** y de forma **empírica**, junto con reposo digestivo e hidratación. Se elige un antibiótico de **amplio espectro** que cubra gramnegativos y anaerobios.',
    'El libro de Giménez menciona como adecuados: **aminopenicilinas con inhibidor de betalactamasas**, **ciprofloxacino** y **cefalosporinas + metronidazol**.',
    'Según la gravedad (Tokyo 2018): **grado I (leve):** cefazolina, cefotetán, cefuroxima, ceftriaxona o cefotaxima (± metronidazol), o ertapenem. **Grado II (moderada):** **piperacilina-tazobactam**; o ceftriaxona, cefepima o ceftazidima (± metronidazol); o ertapenem. **Grado III (grave):** piperacilina-tazobactam; cefepima o ceftazidima (± metronidazol); o un carbapenem (imipenem, doripenem, ertapenem).',
    '**Si es alérgico a la penicilina:** el cuadro no tiene una columna "alérgico". Las opciones que no son penicilinas ni cefalosporinas son las **quinolonas** (ciprofloxacino, levofloxacino; grados I y II) y **aztreonam ± metronidazol** (grado III). Una revisión (2024) propone ciprofloxacino + metronidazol, o moxifloxacino.',
    '**Cuándo NO hace falta:** en el **cólico biliar** (sin infección) que se opera de forma programada **no** se da antibiótico. Se usan antibióticos si hay **sospecha o prueba de infección** de la vía biliar, como la colecistitis aguda.'],
   'fuente': f'{G}, p. 485 (pdf 519) y cuadro 55-5, p. 501 (pdf 534), adaptado de {TG18}; {S}, p. 1497 (pdf 1521); revisión Fico V et al., Medicina (Kaunas) 2024, PMID 39064469'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'Los libros **no fijan** una duración para la colecistitis.',
    'Si se **quita la vesícula** (el foco de infección) la duración es **corta**: una revisión de 2025 indica que en la colecistitis leve o moderada **1 día** de antibiótico tras una colecistectomía exitosa parece suficiente, y que con buen control de la fuente bastan **1 a 4 días**. Es evidencia de baja calidad.'],
   'fuente': 'Masuda S et al., J Hepatobiliary Pancreat Sci 2025, PMID 39537571 (revisión; cita a TG18 y a ensayos clínicos)'},
  {'tipo': 'perla', 'texto': 'El tratamiento de elección es **operar**: la **colecistectomía** (laparoscópica). El antibiótico es un **complemento**. Si el paciente es de **riesgo muy alto**, se drena la vesícula con una **colecistostomía percutánea**.',
   'fuente': f'{S}, p. 1500 (pdf 1524); {G}, p. 485-486 (pdf 519); {A}, p. 19 (pdf 47)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuál es el tratamiento de la colecistitis aguda?', '**Colecistectomía**, con antibiótico endovenoso, reposo digestivo e hidratación.'],
    ['¿Qué gérmenes hay que cubrir?', '**Gramnegativos** (*E. coli*, *Klebsiella*), **anaerobios** y grampositivos.'],
    ['¿Se da antibiótico en el cólico biliar que se opera de forma programada?', '**No**.'],
    ['¿Se usan los mismos antibióticos en la colecistitis y la colangitis?', 'Sí, el cuadro de Tokyo 2018 los agrupa y elige según el **grado de gravedad** (I, II, III).']],
   'fuente': f'{S}, p. 1497 y 1500 (pdf 1521 y 1524); {G}, cuadro 55-5, p. 501 (pdf 534)'},
 ]},

 {'id': 'colangitis-aguda', 'titulo': 'Colangitis aguda', 'bloques': [
  {'tipo': 'p', 'texto': 'La **colangitis aguda** es una **infección ascendente de la vía biliar** que aparece cuando algo **la obstruye** (cálculo, tumor) y las bacterias se multiplican. Se ve **bacteria en la bilis** hasta en el 90% de los casos con cálculo. **Gérmenes:** *Klebsiella*, ***E. coli***, *Enterobacter*, *Pseudomonas* y *Citrobacter*. Los **enterococos** aparecen sobre todo en inmunodeprimidos, casos graves o infección intrahospitalaria.',
   'fuente': f'{S}, p. 1515 (pdf 1539); {G}, p. 502 (pdf 535)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    'Se inicia **de inmediato**, por vía endovenosa, **después de tomar hemocultivos**, sin esperar los resultados.',
    '**Colangitis leve:** cefalosporinas de 3.ª generación (**ceftriaxona** o cefotaxima).',
    '**Colangitis grave** o con stent o dren biliar: cefalosporinas de espectro amplio (**cefepima**) o **piperacilina-tazobactam**, y se añade **vancomicina** si hay riesgo de enterococo.',
    'Según Tokyo 2018: **grado I:** cefazolina, cefotetán, cefuroxima, ceftriaxona o cefotaxima (± metronidazol), o ertapenem. **Grado II:** piperacilina-tazobactam; ceftriaxona, cefepima o ceftazidima (± metronidazol); o ertapenem. **Grado III:** piperacilina-tazobactam; cefepima o ceftazidima (± metronidazol); carbapenem (imipenem, doripenem, ertapenem); o aztreonam ± metronidazol.',
    '**Anaerobios (metronidazol):** hay poca infección por anaerobios, **salvo** si el paciente tiene una **derivación biliodigestiva** (por ejemplo, una anastomosis al intestino).',
    '**Quinolonas:** Giménez las **desaconseja** en colangitis por la **alta resistencia**.',
    '**Si es alérgico a la penicilina:** los libros no dan una opción específica. Las alternativas del cuadro que no son penicilinas ni cefalosporinas son **aztreonam ± metronidazol** (grado III) y las quinolonas (grados I y II, con la advertencia anterior).'],
   'fuente': f'{G}, p. 501-502 (pdf 534-535), cuadro 55-5 adaptado de {TG18}; {S}, p. 1515 (pdf 1539)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    '**4 a 7 días después de controlar la infección** (es decir, después del drenaje de la vía biliar).',
    '**Excepción:** si la infección es por **enterococos o estreptococos**, dura **2 semanas** por el riesgo de **endocarditis**.',
    'Giménez concluye que **5 días** tras el drenaje son suficientes.',
    'Estudios recientes sugieren que **1 a 3 días** podrían bastar tras un buen drenaje, pero la guía vigente sigue siendo 4 a 7 días.'],
   'fuente': f'{G}, p. 502 (pdf 535); Masuda S et al., J Hepatobiliary Pancreat Sci 2025, PMID 39537571 (revisión)'},
  {'tipo': 'perla', 'texto': 'Dos pilares: **antibiótico + drenaje de la vía biliar**. Muchos mejoran solo con antibiótico, pero **todos** necesitan **descompresión** (drenaje) de la vía biliar: es el tratamiento definitivo. Se prefiere el drenaje **endoscópico (CPRE)** o **percutáneo**, porque tiene menos complicaciones que operar. La cirugía definitiva se aplaza hasta que el paciente se estabilice.',
   'fuente': f'{S}, p. 1515 (pdf 1539); {G}, p. 502 (pdf 535); {A}, p. 19 (pdf 47)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuáles son los dos pilares del tratamiento de la colangitis?', '**Antibiótico** y **drenaje** de la vía biliar.'],
    ['¿Cuántos días de antibiótico después del drenaje?', '**4 a 7 días** (según Tokyo 2018). Si es enterococo o estreptococo, **2 semanas**.'],
    ['¿Qué gérmenes causan la colangitis?', 'Sobre todo **gramnegativos**: *E. coli*, *Klebsiella*, *Enterobacter*, *Pseudomonas*.'],
    ['¿Qué es la tríada de Charcot y la pentada de Reynolds?', 'Charcot: **fiebre, ictericia y dolor en hipocondrio derecho**. Reynolds: Charcot + **hipotensión y confusión** (mal pronóstico).']],
   'fuente': f'{S}, p. 1500 y 1515 (pdf 1524 y 1539); {G}, p. 502 (pdf 535)'},
 ]},

 {'id': 'pancreatitis-aguda', 'titulo': 'Pancreatitis aguda: ¿antibiótico?', 'bloques': [
  {'tipo': 'p', 'texto': 'En la **pancreatitis aguda** (incluso la **grave**) **NO** se dan antibióticos de forma **preventiva (profilácticos)**. La complicación infecciosa importante es la **necrosis infectada**, que se trata con antibiótico **más drenaje**. **Gérmenes de la necrosis infectada:** vienen del intestino (translocación bacteriana): **bacilos gramnegativos** (*E. coli*, *Klebsiella*, *Pseudomonas*) y **enterococos**.',
   'fuente': f'{S}, p. 1538-1539 (pdf 1562-1563)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**Pancreatitis sin infección (leve o grave): NINGUNO.** Los metaanálisis mostraron que los antibióticos profilácticos **no reducen** la cirugía, la necrosis infectada ni la mortalidad.',
    '**Por qué no:** además se asocian a infecciones por **grampositivos** (*Staphylococcus aureus*) y a **Candida** (en 5-15% de los pacientes).',
    '**Cuándo SÍ:** si ya había una **infección** al presentarse, o si las imágenes sugieren una **colección infectada** (por ejemplo, **aire** dentro de la colección).',
    '**Necrosis infectada confirmada:** **carbapenémicos** (**meropenem**, imipenem) como **primera opción**, por cómo penetran en el páncreas y por su espectro.',
    '**Alternativas:** quinolonas, metronidazol, cefalosporinas de 3.ª generación y piperacilina. Los que se sabe que **penetran** en la necrosis son: carbapenémicos, quinolonas, metronidazol y cefalosporinas a dosis altas.',
    'En el ABSITE: antibióticos de amplio espectro **no se dan de rutina**, pero sí a los pacientes en **shock séptico**.'],
   'fuente': f'{S}, p. 1538-1540 (pdf 1562-1564); {A}, p. 47 y 62 (pdf 75 y 90)'},
  {'tipo': 'perla', 'texto': 'En la necrosis infectada el antibiótico **no basta**: se necesita **drenaje** (percutáneo o endoscópico) y, si no mejora, **desbridamiento**. Conviene **retrasar** la intervención lo más posible (hasta que la necrosis se **encapsule**; la operación temprana tiene más morbimortalidad). Se sospecha infección ante **fiebre prolongada, leucocitosis o deterioro**, sobre todo **después de 7 días** del inicio; el **aire en la TC** la confirma. Si hay duda, se hace **punción con aguja fina** con tinción de Gram y cultivo.',
   'fuente': f'{S}, p. 1538-1540 (pdf 1562-1564); {A}, p. 47 y 62 (pdf 75 y 90)'},
  {'tipo': 'qa', 'items': [
    ['¿Se dan antibióticos profilácticos en la pancreatitis aguda grave?', '**No**: no bajan la necrosis infectada, la cirugía ni la mortalidad, y aumentan las infecciones por grampositivos y *Candida*.'],
    ['¿Cuándo se dan antibióticos en la pancreatitis?', 'Si hay **infección** al llegar, **colección infectada** (aire en la TC) o **necrosis infectada** demostrada. También en **shock séptico**.'],
    ['¿Qué antibiótico es de primera opción en la necrosis infectada?', '**Carbapenémico** (meropenem o imipenem), porque penetra bien en el páncreas.'],
    ['¿Qué otros antibióticos penetran en la necrosis pancreática?', '**Quinolonas**, **metronidazol** y **cefalosporinas** a dosis altas.'],
    ['¿Cuál es el tratamiento definitivo de la necrosis infectada?', '**Drenaje y desbridamiento** (mejor por pasos, mínimamente invasivo), **retrasados** hasta que la necrosis se encapsule. El antibiótico solo no basta.']],
   'fuente': f'{S}, p. 1538-1540 (pdf 1562-1564); {A}, p. 47 y 62 (pdf 75 y 90)'},
 ]},

 {'id': 'absceso-hepatico-piogeno', 'titulo': 'Absceso hepático piógeno', 'bloques': [
  {'tipo': 'p', 'texto': 'Es una **colección de pus en el hígado** causada por bacterias. Casi siempre es del **lóbulo derecho**. La causa más común es la **vía biliar**; también por infecciones abdominales que llegan por la **vena porta** (apendicitis, diverticulitis). **Gérmenes:** a menudo **mezcla** (40% polimicrobiano). Los que más se cultivan: ***E. coli*** y ***Klebsiella pneumoniae***; también *Staphylococcus aureus*, enterococos, *Streptococcus viridans* y *Bacteroides*. Los **anaerobios** participan en 40-60%. *Klebsiella* se asocia a abscesos **con gas**.',
   'fuente': f'{S}, p. 1454 (pdf 1478); {A}, p. 44 (pdf 72)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    'Se empieza **de inmediato** con antibióticos **endovenosos de amplio espectro**, para controlar la bacteriemia. Antes se toman **muestras de sangre y del absceso** (aspiración) para cultivo de **aerobios y anaerobios**.',
    'Hasta tener el cultivo, se cubre **gramnegativos, grampositivos y anaerobios**. Esquemas que el libro menciona como adecuados: **ampicilina + aminoglucósido + metronidazol**, o una **cefalosporina de 3.ª generación + metronidazol**.',
    'Luego se ajusta según el cultivo.',
    '**Antibiótico solo (sin drenaje):** tiene una mortalidad "prohibitiva" (59-100%). Solo es razonable si el paciente **no puede operarse** o **rechaza** todo procedimiento.',
    'Los libros no dan alternativa específica para el alérgico a la penicilina.'],
   'fuente': f'{S}, p. 1455-1457 (pdf 1479-1481); {A}, p. 44 (pdf 72)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'La duración **no está bien definida** y se ajusta a cada paciente según el **drenaje**.',
    'Se mantiene mientras haya **fiebre, escalofríos o leucocitosis**.',
    'En general se recomienda **2 semanas o más**.'],
   'fuente': f'{S}, p. 1455-1456 (pdf 1479-1480)'},
  {'tipo': 'perla', 'texto': 'Se trata con **antibiótico + DRENAJE**. El **drenaje percutáneo con catéter** (guiado por imagen) es el tratamiento **preferido** para la mayoría. La laparotomía se reserva para cuando falla el drenaje percutáneo o hay que tratar la causa (por ejemplo, apendicitis).',
   'fuente': f'{S}, p. 1456-1457 (pdf 1480-1481); {A}, p. 44 (pdf 72)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuál es el tratamiento del absceso hepático piógeno?', '**Antibióticos endovenosos** de amplio espectro y **drenaje percutáneo** con catéter.'],
    ['¿Qué gérmenes cubro?', '**Gramnegativos** (*E. coli*, *Klebsiella*), grampositivos y **anaerobios**.'],
    ['¿Cuánto tiempo se da el antibiótico?', 'No hay un tiempo fijo; en general **2 semanas o más**, según el drenaje y la evolución.'],
    ['¿Basta el antibiótico solo?', '**No**, salvo que el paciente no pueda someterse al drenaje: la mortalidad sin drenaje es muy alta.']],
   'fuente': f'{S}, p. 1454-1457 (pdf 1478-1481)'},
 ]},

 {'id': 'absceso-hepatico-amebiano', 'titulo': 'Absceso hepático amebiano', 'bloques': [
  {'tipo': 'p', 'texto': 'Lo causa un **protozoo**, ***Entamoeba histolytica***, que llega al hígado por la **vena porta** desde el colon (contagio fecal-oral por quistes). **No es una bacteria**: los cultivos suelen ser negativos y el pus es como **"pasta de anchoas"**. Afecta más a **hombres jóvenes** de zonas endémicas o con viaje a ellas.',
   'fuente': f'{S}, p. 1457-1459 (pdf 1481-1483); {A}, p. 41 (pdf 69)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**De elección: metronidazol** por vía oral. Cura a más del **90%** y la mejoría suele verse en los primeros **3 días**.',
    '**Alternativas:** otros nitroimidazoles (**tinidazol**, secnidazol). Si responde mal o no tolera el metronidazol: **cloroquina** (menos eficaz) o emetina (inyectable y con efectos cardíacos graves).',
    '**Después** del metronidazol se da un **amebicida de acción en la luz del intestino** (**paromomicina**, yodoquinol o furoato de diloxanida) para eliminar el **estado de portador**.',
    '**Cuándo NO hace falta:** en la mayoría **no se necesita drenaje ni aspiración**, solo el metronidazol. Tampoco sirven los **hemocultivos** en este absceso.'],
   'fuente': f'{S}, p. 1459 (pdf 1483); {A}, p. 41 (pdf 69) y p. 30 (pdf 58)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    '**10 días** de metronidazol (Sabiston); el ABSITE dice **7 a 10 días**.',
    '**Aspiración con aguja:** solo si el diagnóstico es **dudoso**, si **no mejora** con metronidazol en pocos días, o si hay **riesgo de rotura** (absceso de **más de 5 cm** o en el **lóbulo izquierdo**).'],
   'fuente': f'{S}, p. 1459 (pdf 1483); {A}, p. 41 (pdf 69)'},
  {'tipo': 'perla', 'texto': 'Piógeno vs amebiano: el amebiano responde al **metronidazol solo**, sin drenaje; el piógeno **necesita drenaje**. El amebiano suele ser **único, del lóbulo derecho**, en **hombres de 20-40 años** con **serología positiva** y **hemocultivo negativo**; el piógeno ocurre en **mayores de 50 años**, con hemocultivo positivo y más ictericia.',
   'fuente': f'{S}, tabla 54.5, p. 1455 (pdf 1479); {A}, p. 41 (pdf 69)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuál es el tratamiento del absceso hepático amebiano?', '**Metronidazol** oral (7 a 10 días), seguido de un amebicida luminal.'],
    ['¿Se drena siempre?', '**No**. Se aspira solo si hay duda diagnóstica, mala respuesta en pocos días o riesgo de rotura.'],
    ['¿Para qué se da paromomicina después?', 'Para eliminar los **quistes del intestino** (estado de portador).'],
    ['¿Qué examen confirma el diagnóstico?', 'La **serología** para *E. histolytica* (el cultivo del absceso o de las heces suele ser negativo).']],
   'fuente': f'{S}, p. 1457-1459 (pdf 1481-1483); {A}, p. 41 (pdf 69)'},
 ]},

 {'id': 'quiste-hidatidico', 'titulo': 'Quiste hidatídico (albendazol)', 'bloques': [
  {'tipo': 'p', 'texto': 'Lo causa un **parásito**, ***Echinococcus granulosus*** (tenia del perro; el humano es huésped accidental). Forma un **quiste**, casi siempre en el **hígado**. **No es una infección bacteriana**, así que no se trata con antibióticos sino con **antiparasitarios (benzimidazoles)**. A veces el quiste se **sobreinfecta con bacterias** y parece un absceso piógeno.',
   'fuente': f'{S}, p. 1460 (pdf 1484); {A}, p. 43 (pdf 71)'},
  {'tipo': 'lista', 'titulo': '¿Qué fármaco?', 'items': [
    '**Albendazol** (o mebendazol). Giménez dice que el albendazol **reemplazó** al mebendazol porque tiene menos efectos tóxicos.',
    'Con el fármaco **solo** el quiste se **reduce** en muchos pacientes, pero **desaparece en menos del 50%**.',
    '**Cuándo se usa solo (sin cirugía):** enfermedad **muy diseminada** o pacientes **no aptos** para operarse (o enfermedad residual que no se puede operar).',
    '**Antes de la cirugía:** el tratamiento preoperatorio **reduce el riesgo de derrame** del contenido del quiste. Por eso se da albendazol **antes y después** de operar.'],
   'fuente': f'{S}, p. 1461 (pdf 1485); {A}, p. 43 (pdf 71); {G}, p. 427 (pdf 460)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'Antes de operar: Giménez indica albendazol **por más de un mes**, lo que **esteriliza el 90%** de los quistes del hígado.',
    'Los libros **no precisan** cuánto tiempo se da **después** de la operación.'],
   'fuente': f'{G}, p. 427 (pdf 460)'},
  {'tipo': 'perla', 'texto': 'El tratamiento de elección es **quirúrgico**: la **pericistectomía total** con **albendazol antes y después** tuvo la **menor** tasa de recidiva, morbilidad y mortalidad. Hay que **evitar la rotura del quiste**: libera protoscólices y puede dar **anafilaxia** y siembra en el peritoneo. El fármaco **solo** cura apenas a un pequeño porcentaje.',
   'fuente': f'{A}, p. 43 (pdf 71); {S}, p. 1460-1461 (pdf 1484-1485)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué fármaco se usa en el quiste hidatídico?', '**Albendazol** (antiparasitario), junto con la **cirugía**.'],
    ['¿El albendazol solo cura el quiste?', '**No** en la mayoría: el quiste desaparece en menos del 50%. Se usa solo si no se puede operar o la enfermedad está muy diseminada.'],
    ['¿Cuál es el mejor tratamiento?', '**Pericistectomía total** con albendazol **antes y después** de la cirugía.'],
    ['¿Qué riesgo tiene romper el quiste durante la cirugía?', '**Anafilaxia** y **siembra** del parásito en el peritoneo.']],
   'fuente': f'{A}, p. 43 (pdf 71); {S}, p. 1460-1461 (pdf 1484-1485)'},
 ]},
]
