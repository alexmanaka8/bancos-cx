# Tratamiento antibiótico por enfermedad: abdomen (infección intraabdominal, apendicitis, diverticulitis, absceso).
# Cada bloque lleva su fuente (página impresa y, entre paréntesis, página del pdf).
S = 'Sabiston 21.ª ed.'
A = 'de Virgilio, ABSITE 3.ª ed.'
G = 'Giménez, Cirugía 2.ª ed.'

# Guías y artículos revisados por pares (solo se usan donde los libros no dicen el dato)
W17 = 'WSES 2017, guía de infecciones intraabdominales (Sartelli, World J Emerg Surg, PMID 28702076)'
WAP = 'WSES Jerusalem 2020, apendicitis aguda (Di Saverio, PMID 32295644)'
WDI = 'WSES 2020, diverticulitis aguda (Sartelli, PMID 32381121)'
STOPIT = 'estudio STOP-IT (Sawyer, N Engl J Med 2015, PMID 25992746)'
CODA = 'estudio CODA (N Engl J Med 2020, PMID 33017106)'

TEMAS = [
 {'id': 'infeccion-intraabdominal', 'titulo': 'Infección intraabdominal y peritonitis', 'bloques': [
  {'tipo': 'p', 'texto': 'La infección intraabdominal es **complicada** cuando pasa del órgano al peritoneo y causa **peritonitis localizada o difusa**. Se divide en **comunitaria** (de la calle) y **asociada a la atención de salud** (hospitalaria, o después de una operación). Los gérmenes vienen de la **flora del intestino**: en la comunitaria, **enterobacterias** (como *E. coli*), **estreptococos** y **anaerobios** (sobre todo *Bacteroides fragilis*). En la hospitalaria hay gérmenes más **resistentes**: *Pseudomonas*, enterococos, *Acinetobacter* y enterobacterias productoras de **BLEE**.',
   'fuente': f'{S}, cap. 11, p. 227 (pdf 251); {WDI}; {W17}'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**Empezar ya.** El antibiótico IV se inicia en cuanto se **sospecha** el cuadro: antes de **8 horas** si no hay shock séptico y en la **primera hora** si hay shock séptico (Surviving Sepsis Campaign).',
    '**Comunitaria leve-moderada (paciente no crítico), de elección:** amoxicilina-ácido clavulánico, **o** ceftriaxona + metronidazol, **o** cefotaxima + metronidazol. Las cefalosporinas **no cubren anaerobios**: por eso llevan metronidazol.',
    '**Alérgico a la penicilina / β-lactámicos:** ciprofloxacino + metronidazol, o moxifloxacino. Con riesgo de **BLEE** (antibiótico en los últimos 90 días, sobre todo cefalosporinas de 3.ª generación o fluoroquinolonas): **ertapenem**.',
    '**Comunitaria grave (paciente crítico):** **piperacilina-tazobactam**, o cefepima + metronidazol. Con riesgo de BLEE: **meropenem** (o imipenem).',
    '**Hospitalaria / posoperatoria:** se usa un espectro **más amplio**. En la no crítica: piperacilina-tazobactam; si hay más riesgo de gérmenes resistentes o es una infección posoperatoria: **meropenem** (o imipenem) y se piensa en cubrir **enterococo**. En el crítico: meropenem o imipenem.',
    '**Pseudomonas** solo se cubre en la infección **hospitalaria**. **Candida** (antifúngico) se considera en la hospitalaria, sobre todo si hubo cirugía abdominal reciente o fuga de anastomosis.',
    'Las **fluoroquinolonas** ya no son primera línea en muchos lugares por resistencia; si se usan, van **con metronidazol**.',
    'En la hospitalaria, en los de riesgo y en los críticos se toman **cultivos durante la operación**, para ampliar o reducir el antibiótico según el resultado.'],
   'fuente': f'{S}, cap. 11, p. 229 (pdf 253); {W17}, apéndices 1 a 4 y texto'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'Con **control del foco adecuado**, el antibiótico se da **unos 4 días** y se suspende. El control del foco es lo que cura; después, el antibiótico dura poco.',
    '**Estudio STOP-IT:** 4 días fijos después del control del foco **frente a** seguir hasta 2 días después de que se resolvieran la fiebre, la leucocitosis y el íleo. Mediana de 4 contra 8 días. **No hubo diferencia** en infección de herida, infección intraabdominal recurrente ni muerte.',
    'La guía WSES recomienda un curso corto de **3 a 5 días** tras el control del foco (recomendación fuerte, evidencia alta).',
    'Si en un paciente crítico con **sepsis que sigue**, la duración se decide **caso por caso**.',
    'Si hay **signos de infección que persisten más allá de 5-7 días** de antibiótico, hay que **buscar** un foco no controlado (por ejemplo, un absceso) y pensar en reoperar o drenar.',
    'En la infección **no complicada** del órgano (por ejemplo, apendicitis no complicada), con buen control del foco **no hace falta** antibiótico después de operar: basta la **dosis única**.'],
   'fuente': f'{A}, p. 402 (pdf 430), {STOPIT}; {S}, cap. 22, p. 543 (pdf 567); {W17}'},
  {'tipo': 'perla', 'texto': 'En la peritonitis y en el absceso, lo que más importa es el **control del foco** (drenar, reparar o resecar lo que está filtrando). El antibiótico **ayuda** pero **no reemplaza** al control del foco. Con buen control, bastan unos **4 días** de antibiótico.',
   'fuente': f'{S}, cap. 11, p. 229 (pdf 253); {A}, p. 402 (pdf 430)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuáles son los gérmenes de la infección intraabdominal comunitaria?', '**Enterobacterias** (*E. coli*), **estreptococos** y **anaerobios** (*Bacteroides fragilis*).'],
    ['¿Qué es lo más importante en el tratamiento de la peritonitis?', 'El **control del foco**, junto con antibiótico IV temprano.'],
    ['¿Cuánto antibiótico se da después de controlar el foco?', 'Unos **4 días** (STOP-IT; la guía WSES dice 3-5 días).'],
    ['¿Por qué una cefalosporina como ceftriaxona va con metronidazol?', 'Porque **no cubre anaerobios**.'],
    ['Sigue con fiebre después de 5-7 días de antibiótico: ¿qué haces?', '**Buscar un foco no controlado** (imagen, drenaje o reoperación); no solo seguir con más antibiótico.'],
    ['¿Cuándo se cubre *Pseudomonas* y *Candida*?', 'En la infección **hospitalaria o posoperatoria**, no en la comunitaria.']],
   'fuente': f'{A}, p. 402 (pdf 430); {S}, cap. 11, p. 229 (pdf 253); {W17}'},
 ]},

 {'id': 'apendicitis', 'titulo': 'Apendicitis aguda', 'bloques': [
  {'tipo': 'p', 'texto': 'La apendicitis aguda es la inflamación del apéndice por **obstrucción de su luz**. Como el apéndice es una parte del ciego, tiene la flora del colon: la infección es **polimicrobiana**, con **gramnegativos y anaerobios**. Los gérmenes que más se aíslan son ***E. coli***, ***Bacteroides fragilis***, **enterococos**, ***Pseudomonas aeruginosa*** y ***Klebsiella***. En una serie de apendicitis perforada, el 65% de los aislamientos fueron *E. coli*.',
   'fuente': f'{S}, cap. 51, p. 1302 y tabla 51.1 (pdf 1326)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**No complicada** (operada): solo **una dosis antes de la incisión**, y **nada después**. Esto es profilaxis. Se da **cefoxitina, cefotetán o cefazolina + metronidazol**.',
    '**No complicada, alérgico a β-lactámicos:** clindamicina + aminoglucósido (gentamicina), aztreonam o una fluoroquinolona; o metronidazol + aminoglucósido o fluoroquinolona.',
    '**Complicada / perforada:** antibiótico **IV de amplio espectro** desde que se hace el diagnóstico, con cobertura de **gramnegativos y anaerobios**.',
    'Esquemas comunitarios de la guía: amoxicilina-clavulánico, o ceftriaxona + metronidazol, o cefotaxima + metronidazol. Si es alérgico: ciprofloxacino + metronidazol, o moxifloxacino. Con riesgo de BLEE: ertapenem. Si es grave: piperacilina-tazobactam.',
    'Los **cultivos** no son obligatorios, **salvo** que el paciente haya estado en el hospital o haya recibido antibióticos hace poco (hay más riesgo de gérmenes resistentes).'],
   'fuente': f'{S}, cap. 51, p. 1306 (pdf 1330) y tabla 10.12 (pdf 233-234); {WAP}; {W17}, apéndices 1 y 2'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    '**No complicada:** **ninguno** después de la operación (la dosis previa basta). La guía WSES lo recomienda con evidencia alta.',
    '**Complicada (perforada) con buen control del foco:** Sabiston indica antibiótico de amplio espectro por **4 a 7 días** después de operar, según la guía IDSA. La guía WSES 2020 recomienda **no pasar de 3 a 5 días**.',
    'Un ensayo pequeño (80 pacientes) mostró que **24 horas** de antibiótico después de operar no empeoró los resultados en apendicitis complicada, y acortó la hospitalización.',
    'Si hay cultivos, se **ajusta** el antibiótico según el resultado.',
    'Si después de operar hay fiebre, leucocitosis, dolor o demora en que vuelva el tránsito, hay que pensar en un **absceso** posoperatorio (10-20% de las perforadas) y pedir **TC**.'],
   'fuente': f'{S}, cap. 51, p. 1306 (pdf 1330); {WAP}, recomendaciones 7.1 y 7.2'},
  {'tipo': 'lista', 'titulo': 'Con absceso o flemón (llega varios días después)', 'items': [
    'No se opera de inmediato: operar un apéndice duro y friable aumenta las complicaciones. El tratamiento inicial es **no quirúrgico**.',
    'Se empieza con **líquidos IV y antibióticos de amplio espectro**, y se confirma con **TC**.',
    '**Absceso** localizado: **drenaje percutáneo guiado por TC**. El catéter se deja **4 a 7 días** con antibióticos.',
    '**Flemón** o muy poco líquido para drenar: **solo antibióticos**, habitualmente **4 a 7 días**.',
    '**Apendicectomía de intervalo** (operar semanas o meses después): ya **no se hace de rutina**; se reserva para quien tiene **síntomas recurrentes**. En adultos se pide **colonoscopia** de seguimiento (un tumor perforado del ciego puede parecer una apendicitis perforada).'],
   'fuente': f'{S}, cap. 51, p. 1308-1309 (pdf 1332-1333); {A}, p. 139 (pdf 167)'},
  {'tipo': 'lista', 'titulo': 'Tratamiento solo con antibióticos (apendicitis NO complicada)', 'items': [
    'La **apendicectomía inmediata** sigue siendo el tratamiento de referencia.',
    'Los metaanálisis: **menos complicaciones** con antibióticos (12% contra 18%), pero **más fracaso** (38% contra 9% con cirugía).',
    'Estudio APPAC: la **recurrencia** fue de 27% al año y el tratamiento con antibióticos **no cumplió** el criterio de no inferioridad frente a la cirugía.',
    'Sabiston lo **reserva** para pacientes de **riesgo quirúrgico muy alto** o que no pueden operarse en ese momento (por ejemplo, anticoagulados con un fármaco sin antídoto).',
    'La guía WSES 2020 dice que se puede **ofrecer** en casos seleccionados de apendicitis no complicada **sin apendicolito**, explicando que puede fallar y que la recurrencia llega hasta **39% a los 5 años**. **No** se recomienda en el embarazo.',
    'Forma de darlo: antibiótico **IV** al inicio y luego **oral**. En la mayoría de los ensayos, **al menos 48 horas IV** y un total de **7 a 10 días**.',
    '**Estudio CODA** (adultos): el antibiótico (10 días) fue no inferior a la cirugía en el estado de salud a los 30 días. El **29%** terminó operado a los 90 días (41% si tenía **apendicolito**, 25% si no). Las complicaciones fueron más frecuentes **solo** en los que tenían apendicolito.'],
   'fuente': f'{S}, cap. 51, p. 1309-1311 (pdf 1333-1335); {WAP}, recomendaciones 2.1 y 2.3; {CODA}'},
  {'tipo': 'perla', 'texto': 'En la apendicitis **no complicada** que se opera, el antibiótico es **una sola dosis antes de la incisión**; **nada después**. En la **perforada** se continúa unos **3 a 7 días** según el control del foco. El **apendicolito** es el dato que más predice fracaso o recurrencia si se trata solo con antibióticos.',
   'fuente': f'{S}, cap. 51, p. 1306 y 1309 (pdf 1330 y 1333); {WAP}; {CODA}'},
  {'tipo': 'qa', 'items': [
    ['Apendicitis no complicada que se opera: ¿cuánto antibiótico?', '**Una dosis antes de la incisión**; después de operar, **ninguno**.'],
    ['Apendicitis perforada con buen control del foco: ¿cuánto antibiótico después?', 'Entre **3 y 7 días** según la fuente: Sabiston dice 4-7 (IDSA) y la guía WSES 2020 dice no más de 3-5.'],
    ['¿Qué gérmenes causan la apendicitis?', 'Flora del colon: **gramnegativos** (*E. coli*) y **anaerobios** (*B. fragilis*); a veces enterococos y *Pseudomonas*.'],
    ['Paciente con masa palpable y varios días de dolor: ¿qué haces?', 'No operar de inmediato: **líquidos, antibiótico**, **TC** y **drenaje percutáneo** si hay absceso.'],
    ['¿Se puede tratar la apendicitis solo con antibióticos?', 'En casos **seleccionados** de apendicitis **no complicada**, sin apendicolito; pero la cirugía sigue siendo el estándar y hay riesgo de **recurrencia**.'],
    ['¿Qué dato aumenta el fracaso del tratamiento con antibióticos?', 'El **apendicolito**.']],
   'fuente': f'{S}, cap. 51, p. 1302-1311 (pdf 1326-1335); {WAP}; {CODA}'},
 ]},

 {'id': 'diverticulitis', 'titulo': 'Diverticulitis aguda', 'bloques': [
  {'tipo': 'p', 'texto': 'Es la inflamación o infección de los **divertículos del colon** (casi siempre el **sigmoides**). Los gérmenes son los de la **flora del colon**: **gramnegativos**, **grampositivos** y **anaerobios**, por eso el antibiótico debe cubrir los tres. Se divide en **no complicada** y **complicada** (absceso, fístula, obstrucción o perforación libre). La clasificación de **Hinchey** describe la gravedad.',
   'fuente': f'{S}, cap. 52, p. 1338-1339 (pdf 1362-1363); {WDI}'},
  {'tipo': 'lista', 'titulo': 'Clasificación de Hinchey modificada', 'items': [
    '**0:** diverticulitis clínica leve.',
    '**Ia:** inflamación alrededor del colon (**flemón**).',
    '**Ib:** **absceso pericólico** pequeño (dentro del mesocolon).',
    '**II:** absceso **pélvico** o a distancia (intraabdominal).',
    '**III:** peritonitis **purulenta** generalizada.',
    '**IV:** peritonitis **fecal**.'],
   'fuente': f'{S}, cap. 52, tabla 52.1 (p. 1338, pdf 1362)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**No complicada, paciente sano:** **puede NO darse antibiótico**. Si es leve, con pocas enfermedades de fondo, sin signos de infección sistémica, con poco dolor y que **tolera la vía oral**, se trata con observación, analgésicos y dieta.',
    '**Sí** se da antibiótico (cobertura de **gramnegativos y anaerobios**) si hay **signos sistémicos** (fiebre, SIRS) o el paciente es de **alto riesgo**: inmunodeprimido, anciano o con enfermedades importantes. Se prefiere la **vía oral** cuando se puede.',
    'El ensayo **DIABOLO** (primer episodio, Hinchey Ia o Ib) usó amoxicilina-ácido clavulánico en el grupo con antibiótico; **no hubo diferencia** en la recuperación ni en las complicaciones con o sin antibiótico.',
    '**Complicada (absceso, perforación, peritonitis):** antibiótico **IV de amplio espectro**, que cubra gramnegativos, grampositivos y anaerobios. Se elige según la gravedad y el riesgo de resistencia (BLEE); se pueden usar los mismos esquemas de la infección intraabdominal.',
    'Con **aire fuera de la luz** (gas pericólico) en la TC se sugiere probar tratamiento no operatorio **con antibiótico**.',
    '**Alérgico a β-lactámicos:** se usan los esquemas alternativos de la infección intraabdominal (ciprofloxacino + metronidazol, o moxifloxacino).'],
   'fuente': f'{S}, cap. 52, p. 1339 (pdf 1363); {A}, p. 126 (pdf 154); {WDI}; {W17}, apéndice 1'},
  {'tipo': 'lista', 'titulo': 'Absceso diverticular (Hinchey Ib y II)', 'items': [
    'Los abscesos **pequeños** se pueden tratar **solo con antibióticos**; los **grandes** necesitan **drenaje**.',
    'Cuánto es "pequeño": la guía WSES usa **menos de 4-5 cm** (antibióticos solos) y **mayor** (drenaje percutáneo + antibióticos). El ABSITE usa **3 cm** como límite para el drenaje percutáneo.',
    'Si el drenaje percutáneo **no es posible** y el paciente está estable, se puede intentar **antibióticos solos** con vigilancia estrecha; si **empeora** o el absceso no se reduce, **cirugía**.',
    'Un absceso que **no se puede drenar** por vía percutánea y **no responde** al tratamiento necesita **cirugía urgente**.'],
   'fuente': f'{S}, cap. 52, p. 1338 (pdf 1362); {A}, p. 126 (pdf 154); {WDI}'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    '**Peritonitis (Hinchey III-IV)** operada con buen control del foco: **4 días** de antibiótico después de la operación (STOP-IT); no hace falta alargar hasta que se normalicen los datos.',
    'Si después de **5 a 7 días** de antibiótico sigue con signos de sepsis, hay que **buscar** otro foco.',
    '**Hinchey III-IV** es una **urgencia quirúrgica**: se controla la fuente (resección y limpieza de la contaminación); el antibiótico se suma a eso.'],
   'fuente': f'{A}, p. 402 (pdf 430); {S}, cap. 52, p. 1339 (pdf 1363); {WDI}'},
  {'tipo': 'perla', 'texto': 'En la **diverticulitis NO complicada** de un paciente sano y sin signos sistémicos, **no hace falta antibiótico**: no acelera la recuperación ni evita complicaciones. El antibiótico se reserva para la **complicada** y para el paciente con signos sistémicos o de **alto riesgo**.',
   'fuente': f'{S}, cap. 52, p. 1339 (pdf 1363); {A}, p. 126 (pdf 154); {WDI}'},
  {'tipo': 'qa', 'items': [
    ['¿Toda diverticulitis necesita antibiótico?', '**No.** La no complicada, en paciente sano y sin signos sistémicos, se puede tratar **sin antibiótico**.'],
    ['¿A quién sí le das antibiótico en la diverticulitis no complicada?', 'Al que tiene **signos sistémicos** (fiebre, SIRS) o es de **alto riesgo** (inmunodeprimido, anciano, comorbilidades).'],
    ['¿Qué debe cubrir el antibiótico?', '**Gramnegativos, grampositivos y anaerobios** (la flora del colon).'],
    ['Absceso diverticular pequeño: ¿qué haces?', '**Antibióticos solos**. Si es grande (más de 4-5 cm), **drenaje percutáneo** + antibióticos.'],
    ['Peritonitis difusa por diverticulitis perforada: ¿cuánto antibiótico después de operar?', '**4 días** (si el control del foco fue adecuado).']],
   'fuente': f'{S}, cap. 52, p. 1338-1339 (pdf 1362-1363); {A}, p. 126 y 402 (pdf 154 y 430); {WDI}'},
 ]},

 {'id': 'absceso-intraabdominal', 'titulo': 'Absceso intraabdominal', 'bloques': [
  {'tipo': 'p', 'texto': 'Es una **colección delimitada de líquido infectado** dentro del abdomen (cavidad peritoneal, retroperitoneo o pelvis). Puede ser **primario** (una infección que se rompe y queda delimitada, por ejemplo apendicitis perforada o diverticulitis con absceso), **primario diferido** (perforación o **fuga de anastomosis** que luego forma el absceso) o **secundario** (una colección estéril que se infecta, como un seudoquiste pospancreatitis). Los gérmenes son los de la flora intestinal (**enterobacterias**, **estreptococos**, **anaerobios** como *B. fragilis*); si es **posoperatorio u hospitalario**, hay más riesgo de gérmenes **resistentes** y se considera cubrir **enterococo**.',
   'fuente': f'{S}, cap. 11, p. 227-229 y tabla 11.4 (pdf 251-253); {W17}'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    'Antibiótico **IV** en cuanto se sospecha o se confirma el absceso (antes de 8 h; en la primera hora si hay shock séptico).',
    'Se usan los **mismos esquemas de la infección intraabdominal**: comunitaria leve-moderada con amoxicilina-clavulánico o ceftriaxona + metronidazol; grave con piperacilina-tazobactam; hospitalaria o posoperatoria con piperacilina-tazobactam o meropenem.',
    'En el absceso **hospitalario o posoperatorio** se toman **cultivos** durante el drenaje o la operación, para ajustar el antibiótico.',
    'Pacientes **frágiles** (ancianos, desnutridos, inmunodeprimidos, con enfermedades crónicas) tienen más riesgo de que falle el control del foco.'],
   'fuente': f'{S}, cap. 11, p. 229-230 (pdf 253-254); {W17}'},
  {'tipo': 'lista', 'titulo': 'Control del foco: el drenaje', 'items': [
    'La **pared del absceso** y su **pH bajo** impiden que lleguen las células de defensa y los antibióticos. Por eso el absceso **necesita drenaje**, además del antibiótico.',
    '**Primera opción: drenaje percutáneo** guiado por ecografía o TC (menos complicaciones que la cirugía). Si el paciente está estable puede esperar **hasta 24 horas**, siempre con antibiótico IV adecuado y vigilancia.',
    'Absceso **menor de 5 cm:** se puede tratar con antibióticos y **aspiración** del contenido, sin dejar dren. Los **mayores** necesitan un **dren** hasta que la cavidad se cierre.',
    '**Drenaje quirúrgico** si: no hay drenaje percutáneo disponible, el absceso es **complejo y multicompartimental**, **falló** el drenaje percutáneo, está en un sitio **inaccesible** (rodeado de asas), o hay **aire libre masivo** o **peritonitis difusa**.',
    'En el paciente estable con apendicitis o diverticulitis con absceso, se puede **drenar y esperar** para operar la causa más adelante (4 a 6 semanas), porque es más seguro.'],
   'fuente': f'{S}, cap. 11, p. 229-230 (pdf 253-254)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'Con **control del foco adecuado**, el curso es corto: **unos 4 días** (STOP-IT) y la guía WSES recomienda **3 a 5 días**.',
    'En el **absceso apendicular** drenado, Sabiston deja el catéter **4 a 7 días** con antibióticos; y si solo hay flemón, **antibióticos 4 a 7 días**.',
    'Si hay **fiebre o signos de infección** que persisten después de 5-7 días, buscar un foco **no controlado** (otro absceso, drenaje mal ubicado).',
    'El dren se retira según el **débito diario** y las imágenes de control.'],
   'fuente': f'{S}, cap. 11, p. 229 (pdf 253), cap. 51, p. 1308-1309 (pdf 1332-1333); {A}, p. 402 (pdf 430); {W17}'},
  {'tipo': 'perla', 'texto': 'El absceso intraabdominal **no se cura solo con antibióticos** (por lo general): necesita **drenaje**. La primera opción es el **drenaje percutáneo**; la cirugía queda para cuando falla o no es posible. Los abscesos **pequeños** (menos de 5 cm) pueden resolverse con aspiración y antibióticos.',
   'fuente': f'{S}, cap. 11, p. 229 (pdf 253); {A}, p. 406 (pdf 434)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuál es el tratamiento del absceso intraabdominal?', '**Antibiótico IV** + **control del foco** con **drenaje** (percutáneo de primera opción, cirugía si falla).'],
    ['¿Por qué el antibiótico solo no basta?', 'Porque la **pared del absceso** y su pH bajo **impiden** que lleguen las defensas y los antibióticos.'],
    ['¿Cuándo está indicado el drenaje quirúrgico?', 'Absceso **complejo/multicompartimental**, **falla** del percutáneo, sitio **inaccesible**, **peritonitis difusa** o **aire libre** masivo.'],
    ['Absceso pequeño (menos de 5 cm): ¿qué haces?', '**Antibióticos y aspiración** percutánea, sin dejar dren.'],
    ['¿Cuánto antibiótico después de controlar el foco?', 'Unos **4 días** (3-5 según la guía WSES).'],
    ['¿Cuándo se retira el dren?', 'Según el **débito diario** y las **imágenes** que muestran que la cavidad se cerró.']],
   'fuente': f'{S}, cap. 11, p. 229-230 (pdf 253-254); {A}, p. 402 (pdf 430); {W17}'},
 ]},
]
