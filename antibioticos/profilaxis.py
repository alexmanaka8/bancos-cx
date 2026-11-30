# Contenido de la sección "Profilaxis quirúrgica" del apartado Antibióticos.
# Cada bloque lleva su fuente. Lo junta armar.py en docs/datos/antibioticos.json.
S = 'Sabiston 21.ª ed.'
A = 'de Virgilio, ABSITE 3.ª ed.'

SECCION = {
 'id': 'profilaxis',
 'titulo': 'Profilaxis quirúrgica',
 'icono': '🛡️',
 'resumen': 'Antibiótico ANTES de operar para que no se infecte la herida: cuándo sí, cuál, a qué hora y hasta cuándo.',
 'temas': [
  {'id': 'que-es', 'titulo': '¿Qué es y para qué sirve?', 'bloques': [
   {'tipo': 'p', 'texto': 'La **profilaxis antibiótica** es dar un antibiótico **antes de la operación** a un paciente que **no tiene infección**, para **prevenir la infección del sitio quirúrgico (ISQ)**. No es para tratar una infección que ya existe.',
    'fuente': f'{S}, cap. 10, p. 207-208 (pdf 231-232)'},
   {'tipo': 'lista', 'titulo': 'Por qué importa', 'items': [
     'La ISQ es la infección más frecuente adquirida en el hospital: **20%** de todas las infecciones hospitalarias.',
     'Se complica con ISQ el **2-5%** de las operaciones.',
     'Alrededor del **60%** de las ISQ se pueden **prevenir** siguiendo las guías.',
     'Dos de las medidas más sencillas para prevenirla: **elegir bien el antibiótico** y darlo **en la hora previa a la incisión**.'],
    'fuente': f'{S}, cap. 11, p. 223 (pdf 247) y cap. 10, p. 207 (pdf 231)'},
   {'tipo': 'lista', 'titulo': 'Tipos de ISQ (según profundidad)', 'items': [
     '**Incisional superficial:** solo piel y tejido subcutáneo.',
     '**Incisional profunda:** fascia y músculo.',
     '**De órgano/espacio:** cualquier parte abierta o manipulada en la operación que no sea la pared (por ejemplo, un absceso intraabdominal).',
     'Cuenta como ISQ si aparece en los **30 días** siguientes, o hasta **1 año** si se dejó un implante (por ejemplo, una malla).'],
    'fuente': f'{S}, cap. 11, tabla 11.1, p. 223-224 (pdf 247-248)'},
  ]},
  {'id': 'heridas', 'titulo': 'Tipos de herida (clasificación de los CDC)', 'bloques': [
   {'tipo': 'tabla', 'cols': ['Tipo', 'Qué es', 'Ejemplos', 'Riesgo de infección'],
    'filas': [
     ['**I · Limpia**', 'No hay inflamación y **no se entra** a vía respiratoria, digestiva, genital ni urinaria. Cierre primario.', 'Hernioplastia; operaciones que no abren víscera hueca', '1-3%'],
     ['**II · Limpia-contaminada**', 'Se entra a vía respiratoria, digestiva, genital o urinaria **de forma controlada**, sin contaminación inusual.', 'Colecistectomía (vía biliar), apendicectomía sin perforación, cirugía de colon programada', '5-8%'],
     ['**III · Contaminada**', 'Heridas accidentales **recientes**, falla grande de la técnica estéril, **derrame** del tubo digestivo o inflamación aguda **sin pus**.', 'Herida traumática fresca, derrame intestinal durante la cirugía', '20-25%'],
     ['**IV · Sucia-infectada**', 'Herida traumática **antigua** con tejido muerto, **infección ya presente** o **víscera perforada**. Los gérmenes estaban antes de operar.', 'Apendicitis perforada con pus, peritonitis por perforación', '30-40%']],
    'fuente': f'{S}, tabla 10.11 (pdf 231), tabla 11.2 (pdf 249) y tabla 12.4 (pdf 266, tasas)'},
   {'tipo': 'perla', 'texto': 'Truco para recordarlo: **¿se abrió una víscera hueca?** No → limpia. Sí, controlado → limpia-contaminada. Sí, con derrame o trauma fresco → contaminada. Ya había pus o perforación → sucia.',
    'fuente': f'Resumen de la tabla 10.11 de {S}'},
  ]},
  {'id': 'cuando', 'titulo': '¿Cuándo SÍ y cuándo NO se da?', 'bloques': [
   {'tipo': 'tabla', 'cols': ['Herida', '¿Profilaxis?'],
    'filas': [
     ['Limpia', '**Por lo general NO**. **Sí** si se coloca una **prótesis permanente** (por ejemplo, malla) o si el paciente tiene un riesgo muy alto de infección por sus enfermedades.'],
     ['Limpia-contaminada', '**SÍ** (colon, vía biliar, apéndice, estómago con apertura de la luz, etc.).'],
     ['Contaminada y sucia', 'Aquí la contaminación o la infección **ya existen**: el antibiótico se usa como **tratamiento**, no como profilaxis (ver la sección "Tratamiento por enfermedad").']],
    'fuente': f'{S}, cap. 10, p. 208 (pdf 232); tabla 11.2 (pdf 249); Bratzler DW et al., guía ASHP/IDSA/SIS/SHEA 2013'},
   {'tipo': 'perla', 'texto': 'En una **hernioplastia con malla** sí se da profilaxis (cefazolina), aunque sea una herida limpia, porque se deja una **prótesis**.',
    'fuente': f'{S}, cap. 10, p. 208 y tabla 10.12 (pdf 232-233)'},
  ]},
  {'id': 'reglas', 'titulo': 'Las 4 reglas: cuál, cuándo, repetir y hasta cuándo', 'bloques': [
   {'tipo': 'lista', 'titulo': '1. ¿Cuál antibiótico?', 'items': [
     'Debe cubrir los gérmenes **del lugar que se opera**.',
     'Herida limpia: gérmenes de la **piel**, sobre todo ***Staphylococcus aureus*** y estafilococos coagulasa negativos.',
     'Cirugía limpia-contaminada del abdomen y la vía biliar: además hay que cubrir **bacilos gramnegativos** y **enterococos**.',
     'En la mayoría de operaciones se usa **cefazolina** (cefalosporina de 1.ª generación): es barata, tiene buen espectro y dura lo suficiente.',
     'Si la cirugía entra a **colon** o a un intestino obstruido, hay que cubrir **anaerobios**: cefazolina **+ metronidazol**, o cefoxitina.',
     'Paciente **colonizado por MRSA**: se puede **añadir una dosis de vancomicina**.'],
    'fuente': f'{S}, cap. 10, p. 208 (pdf 232) y tabla 10.12 nota b (pdf 234); {A}, p. 402 (pdf 430)'},
   {'tipo': 'lista', 'titulo': '2. ¿Cuándo se pone?', 'items': [
     'En los **60 minutos antes de la incisión** (no al llegar a sala ni después de operar).',
     'Con **vancomicina** y **fluoroquinolonas** (que pasan lento) se empieza en los **120 minutos** previos.',
     'El estudio multicéntrico TRAPE (Trial to Reduce Antimicrobial Prophylaxis Errors) mostró el menor riesgo de infección cuando se daba en los 60 minutos previos.'],
    'fuente': f'{S}, cap. 10, p. 208 (pdf 232) y tabla 10.12 nota a (pdf 234); {A}, p. 402 (pdf 430)'},
   {'tipo': 'lista', 'titulo': '3. ¿Cuándo se repite durante la cirugía?', 'items': [
     'Si la operación **dura más** que el intervalo de redosis (más o menos **2 semividas** del antibiótico).',
     '**Cefazolina: repetir cada 4 horas.** Cefoxitina y ampicilina-sulbactam: cada 2 horas.',
     'Si el **sangrado pasa de 1500 mL**.',
     'Puede no hacer falta repetir si el paciente tiene **insuficiencia renal** (el antibiótico dura más).'],
    'fuente': f'{S}, cap. 10, p. 208 (pdf 232), tabla 10.12 nota a (pdf 234) y tabla 10.13 (pdf 236)'},
   {'tipo': 'lista', 'titulo': '4. ¿Hasta cuándo?', 'items': [
     'Casi siempre basta **una sola dosis**.',
     'Si se continúa después de operar: **menos de 24 horas**. (En cirugía cardíaca, como máximo 48 h.)',
     '**No** se sigue dando antibiótico "porque el paciente tiene un dren".',
     '**No** se pone antibiótico tópico (en crema o polvo) sobre la incisión.'],
    'fuente': f'{S}, cap. 10, p. 208 (pdf 232); cap. 11, p. 224 (pdf 248)'},
  ]},
  {'id': 'por-cirugia', 'titulo': 'Qué se da en cada cirugía (cirugía general)', 'bloques': [
   {'tipo': 'tabla', 'cols': ['Cirugía', 'Antibiótico recomendado', 'Si es alérgico a β-lactámicos'],
    'filas': [
     ['**Hernia** (hernioplastia o herniorrafia)', 'Cefazolina', 'Clindamicina o vancomicina'],
     ['**Colecistectomía laparoscópica**, bajo riesgo', '**Ninguno**', '—'],
     ['**Colecistectomía laparoscópica**, alto riesgo (ver abajo) y **vía biliar abierta**', 'Cefazolina (o cefoxitina, cefotetán, ceftriaxona, ampicilina-sulbactam)', 'Clindamicina o vancomicina + aminoglucósido, aztreonam o fluoroquinolona; o metronidazol + aminoglucósido o fluoroquinolona'],
     ['**Apendicectomía** por apendicitis **no complicada**', 'Cefoxitina, cefotetán o **cefazolina + metronidazol**', 'Clindamicina + aminoglucósido, aztreonam o fluoroquinolona; o metronidazol + aminoglucósido o fluoroquinolona'],
     ['**Intestino delgado** sin obstrucción', 'Cefazolina', 'Clindamicina + aminoglucósido, aztreonam o fluoroquinolona'],
     ['**Intestino delgado** con obstrucción', 'Cefazolina + metronidazol, cefoxitina o cefotetán', 'Metronidazol + aminoglucósido o fluoroquinolona'],
     ['**Colon y recto**', '**Cefazolina + metronidazol**, cefoxitina, cefotetán, ampicilina-sulbactam, ceftriaxona + metronidazol o ertapenem', 'Clindamicina + aminoglucósido, aztreonam o fluoroquinolona; o metronidazol + aminoglucósido o fluoroquinolona'],
     ['**Estómago y duodeno** que abren la luz (bariátrica, Whipple)', 'Cefazolina', 'Clindamicina o vancomicina + aminoglucósido, aztreonam o fluoroquinolona'],
     ['Antirreflujo y otras **sin abrir la luz** digestiva', 'Solo en pacientes de alto riesgo: cefazolina', 'Igual que la fila anterior'],
     ['**Vascular**', 'Cefazolina', 'Clindamicina o vancomicina']],
    'fuente': f'{S}, tabla 10.12 (pdf 233-234), tomada de Bratzler et al. 2013'},
   {'tipo': 'lista', 'titulo': 'Colecistectomía laparoscópica: factores de ALTO riesgo', 'items': [
     'Cirugía de emergencia, colecistitis aguda, ictericia, embarazo.',
     'Diabetes, inmunodepresión, edad mayor de 70 años, ASA 3 o más.',
     'Cirugía larga, rotura de la vesícula o derrame de bilis, conversión a cirugía abierta.',
     'Cólico en los 30 días previos, vesícula no funcionante, colocación de una prótesis.',
     'Como muchos de estos no se saben antes de operar, es razonable dar **una sola dosis a todos**.'],
    'fuente': f'{S}, tabla 10.12 nota l (pdf 235)'},
   {'tipo': 'lista', 'titulo': 'Estómago y duodeno: cuándo es "alto riesgo"', 'items': [
     'pH gástrico alto (toma IBP o anti-H2), perforación, motilidad reducida, obstrucción de la salida gástrica, sangrado, obesidad mórbida o cáncer.'],
    'fuente': f'{S}, tabla 10.12 nota e (pdf 235)'},
   {'tipo': 'perla', 'texto': '**Ceftriaxona** no se usa como profilaxis de una colecistectomía por **cólico biliar** sin infección. Se reserva para cuando ya hay **colecistitis aguda** o infección de la vía biliar.',
    'fuente': f'{S}, tabla 10.12 nota k (pdf 235)'},
   {'tipo': 'perla', 'texto': 'En **cirugía de colon programada**, además del antibiótico EV, a la mayoría se le hace **preparación mecánica del intestino** con antibiótico **oral** (neomicina + eritromicina, o neomicina + metronidazol).',
    'fuente': f'{S}, tabla 10.12 nota m (pdf 235)'},
  ]},
  {'id': 'alergia', 'titulo': 'Paciente alérgico a la penicilina', 'bloques': [
   {'tipo': 'lista', 'items': [
     'La alternativa básica es **clindamicina** o **vancomicina** (cubren gérmenes de la piel).',
     'Si la cirugía también tiene riesgo de **gramnegativos** (abdomen, vía biliar), se **añade** un aminoglucósido (**gentamicina**), **aztreonam** o una **fluoroquinolona**.',
     'Si además hay riesgo de **anaerobios** (colon, apéndice), se usa **clindamicina** o **metronidazol** en la combinación.'],
    'fuente': f'{S}, tabla 10.12 y nota d (pdf 233-234)'},
  ]},
  {'id': 'dosis', 'titulo': 'Dosis de referencia (adulto)', 'plegado': True, 'bloques': [
   {'tipo': 'p', 'texto': 'Dosis **única antes de la incisión** en adultos con riñón normal. Es un dato de apoyo: lo importante es saber **cuál** antibiótico y **cuándo**.',
    'fuente': f'{S}, tabla 10.13 (pdf 236)'},
   {'tipo': 'tabla', 'cols': ['Antibiótico', 'Dosis adulto', 'Repetir cada'],
    'filas': [
     ['**Cefazolina**', '2 g (3 g si pesa 120 kg o más)', '4 h'],
     ['Cefoxitina', '2 g', '2 h'],
     ['Cefuroxima', '1,5 g', '4 h'],
     ['Ceftriaxona', '2 g', 'no hace falta'],
     ['Ampicilina-sulbactam', '3 g', '2 h'],
     ['Piperacilina-tazobactam', '3,375 g', '2 h'],
     ['Ertapenem', '1 g', 'no hace falta'],
     ['**Metronidazol**', '500 mg', 'no hace falta'],
     ['**Clindamicina**', '900 mg', '6 h'],
     ['**Vancomicina**', '15 mg/kg', 'no hace falta'],
     ['Gentamicina', '5 mg/kg (dosis única)', 'no hace falta'],
     ['Ciprofloxacino', '400 mg', 'no hace falta'],
     ['Aztreonam', '2 g', '4 h']],
    'fuente': f'{S}, tabla 10.13 (pdf 236)'},
  ]},
  {'id': 'otras-medidas', 'titulo': 'Otras medidas que previenen la ISQ', 'bloques': [
   {'tipo': 'lista', 'items': [
     '**Baño o ducha** con jabón o antiséptico la noche anterior o la mañana de la cirugía.',
     'Preparar la piel con un antiséptico **a base de alcohol**.',
     'El vello se **recorta con máquina**, no con navaja (rasurar aumenta la infección).',
     'Mantener al paciente **caliente** (normotermia).',
     'Mantener la **glucosa por debajo de 200 mg/dL**.',
     'Dar **oxígeno** complementario.',
     'Retirar la **sonda urinaria** antes de los 2 días si se puede.',
     'Factores del paciente que aumentan el riesgo: tabaco, desnutrición, obesidad, diabetes, corticoides, edad, inmunodepresión.'],
    'fuente': f'{S}, cap. 11, p. 224-225 y cuadro 11.1 (pdf 248-249); {A}, p. 402 (pdf 430)'},
  ]},
  {'id': 'preguntas-tipicas', 'titulo': 'Lo que suele preguntar el doctor', 'bloques': [
   {'tipo': 'qa', 'items': [
     ['¿Cuál es el antibiótico de profilaxis más usado?', '**Cefazolina**, una cefalosporina de 1.ª generación.'],
     ['¿Cuándo se administra?', 'En los **60 minutos antes de la incisión** (120 min si es vancomicina o fluoroquinolona).'],
     ['¿La cefazolina sola sirve para una colectomía?', '**No**: no cubre **anaerobios**. Se le añade **metronidazol** (o se usa cefoxitina).'],
     ['¿Cuánto tiempo se mantiene?', 'Casi siempre **una dosis**; nunca más de **24 horas**.'],
     ['¿Se deja antibiótico porque el paciente tiene dren?', '**No**.'],
     ['¿Cuándo se repite la cefazolina en el quirófano?', 'Si la cirugía pasa de **4 horas** o el sangrado pasa de **1500 mL**.'],
     ['¿Una hernia inguinal con malla lleva profilaxis?', '**Sí**, cefazolina, porque se deja una prótesis.'],
     ['Colecistectomía laparoscópica programada de bajo riesgo: ¿profilaxis?', 'Según la guía, **no hace falta**; aunque es razonable una sola dosis porque muchos factores de riesgo no se saben antes.'],
     ['Paciente alérgico a la penicilina que va a hernioplastia: ¿qué le das?', '**Clindamicina** o **vancomicina**.']],
    'fuente': f'{S}, cap. 10, p. 207-212 (pdf 231-236); {A}, p. 402 (pdf 430)'},
  ]},
 ],
}
