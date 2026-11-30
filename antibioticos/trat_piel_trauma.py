# Tratamiento por enfermedad: piel, partes blandas y trauma.
# Cada bloque lleva su fuente (página impresa y página del pdf). Lo junta armar.py en docs/datos/antibioticos.json.
S = 'Sabiston 21.ª ed.'
A = 'de Virgilio, ABSITE 3.ª ed.'
G = 'Giménez, Cirugía, 2.ª ed.'
WSES = 'WSES/GAIS/WSIS/SIS-E/AAST, guía de rutas clínicas de infecciones de piel y partes blandas 2022 (PMID 35033131)'
ACIP = 'ACIP, Prevención de tétanos, difteria y tos ferina, MMWR 2018 (PMID 29702631)'

TEMAS = [
 # ------------------------------------------------------------------ 1
 {'id': 'isq-instalada', 'titulo': 'Infección del sitio quirúrgico (ISQ) ya instalada', 'bloques': [
  {'tipo': 'p', 'texto': 'Es la infección de la herida o de la zona operada que aparece **después** de la cirugía (hasta **30 días**, o 1 año si se dejó un implante). El germen más frecuente es ***Staphylococcus aureus***, seguido de estafilococos coagulasa negativos, *Enterococcus*, *E. coli*, *Enterobacter* y *Pseudomonas aeruginosa*. **SARM** (*S. aureus* resistente a meticilina) es más grave y más difícil de tratar.',
   'fuente': f'{S}, cap. 12, p. 242-243 (pdf 266-267); cap. 11, tabla 11.1, p. 224 (pdf 248)'},
  {'tipo': 'lista', 'titulo': '¿Cuándo basta abrir la herida y cuándo hay que dar antibiótico?', 'items': [
    '**Siempre:** la herida infectada **se abre** para que drene el pus, y se **desbrida** si hay tejido muerto o infectado. Es el **control de la fuente**.',
    '**ISQ superficial:** puede **bastar abrirla**.',
    '**ISQ profunda:** se abre, se drena, se toma **cultivo** y se inicia antibiótico empírico, que luego se ajusta al cultivo.',
    '**ISQ de órgano o espacio** (por ejemplo, absceso dentro del abdomen): drenaje guiado por imagen (TC o ecografía) si está localizado; cirugía (laparoscópica o abierta) si hay varias zonas o infección diseminada.',
    '**Se agrega antibiótico (EV u oral)** cuando hay **signos de infección sistémica**: fiebre mayor de **38,5 °C**, pulso mayor de **110 por minuto** o leucocitos mayores de **12 000**.',
    '**También se agrega** cuando hay **celulitis**: el enrojecimiento pasa de **5 cm** del borde de la herida.'],
   'fuente': f'{S}, cap. 12, p. 243-244 (pdf 267-268); cap. 11, p. 224-225 y cuadro 11.2 (pdf 248-249); {G}, cap. 9, p. 73 (pdf 107)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**Primero cultivo** (muestra del drenaje o de la secreción) y luego **ajustar** el antibiótico al resultado.',
    '**Si hay factores de riesgo de SARM:** cubrirlo con **vancomicina**, daptomicina, linezolid o ceftarolina.',
    '**Si la cirugía fue en axila, ingle, periné, genitales o tubo digestivo:** el antibiótico debe cubrir **gramnegativos** y **anaerobios**.',
    'La herida se cura con **gasa húmeda** (suero fisiológico), al menos una vez al día.',
    'Los libros **no dan una lista cerrada** de primera elección y alternativas para la ISQ: dicen que depende del germen, del sitio operado y del cultivo.'],
   'fuente': f'{S}, cap. 12, p. 244 (pdf 268); cap. 11, p. 224 (pdf 248); {G}, cap. 9, p. 73 (pdf 107)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'Sabiston dice que el antibiótico debe **reducirse a tiempo** (bajar la intensidad cuando llega el cultivo) para no crear resistencia. **No da un número de días.**',
    'Lo que más pesa es el **control de la fuente**: abrir, drenar y desbridar bien.'],
   'fuente': f'{S}, cap. 11, p. 224 (pdf 248) y cuadro 11.2, p. 225 (pdf 249)'},
  {'tipo': 'perla', 'texto': 'En la ISQ, **lo principal es abrir y drenar**, no el antibiótico. Un poco de enrojecimiento alrededor de la herida en la primera semana, sin hinchazón ni secreción, no es infección. Además, **el antibiótico que se da por varios días después de operar no previene la ISQ**: solo aumenta la resistencia.',
   'fuente': f'{S}, cap. 12, p. 243 (pdf 267) y cap. 11, p. 224 (pdf 248); {G}, cap. 9, p. 73-74 (pdf 107)'},
  {'tipo': 'perla', 'texto': '**Fiebre en las primeras 48 horas** después de la cirugía casi nunca es por ISQ. Si ocurre con una herida mala, hay que pensar en infección por ***Streptococcus pyogenes*** o por ***Clostridium***, que avanzan rápido.',
   'fuente': f'{G}, cap. 9, p. 73 (pdf 107)'},
  {'tipo': 'qa', 'items': [
    ['Paciente con herida operatoria enrojecida y con pus, sin fiebre. ¿Qué haces?', '**Abrir la herida**, drenar, desbridar si hay tejido muerto y curar. El antibiótico solo si hay signos sistémicos o celulitis extensa.'],
    ['¿Cuándo sí das antibiótico en una ISQ?', 'Fiebre mayor de **38,5 °C**, pulso mayor de **110**, leucocitos mayores de **12 000**, o enrojecimiento que pasa de **5 cm** del borde.'],
    ['¿Qué haces antes de cambiar el antibiótico?', 'Enviar **cultivo** del pus o de la secreción y ajustar el antibiótico al resultado.'],
    ['¿Cómo se trata una ISQ de órgano o espacio, por ejemplo un absceso en el abdomen?', '**Drenaje** (percutáneo guiado por TC o ecografía si está localizado; quirúrgico si son varios o está diseminado) **más** antibiótico.']],
   'fuente': f'{S}, cap. 12, p. 243-244 (pdf 267-268); cap. 11, p. 224-225 (pdf 248-249)'},
 ]},

 # ------------------------------------------------------------------ 2
 {'id': 'celulitis-absceso', 'titulo': 'Celulitis y absceso de piel (incluido SARM)', 'bloques': [
  {'tipo': 'p', 'texto': 'La **celulitis** es una infección bacteriana aguda de la piel y del tejido de debajo (dermis y subcutáneo), sobre todo en las piernas. El **absceso** es una **colección de pus** en la dermis o más profundo. Germen del **absceso**: casi siempre ***S. aureus***. Germen de la **celulitis sin pus** (la típica): **estreptococos** y *S. aureus*. **SARM** es una causa poco común de celulitis típica, pero hay que tenerlo en cuenta en la celulitis con pus.',
   'fuente': f'{WSES}; {G}, cap. 9, p. 74 (pdf 107)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico? (absceso)', 'items': [
    '**El tratamiento principal es el drenaje:** incisión, sacar el pus y romper los tabiques. La herida se deja **abierta** con una gasa suelta.',
    '**El antibiótico solo en casos seleccionados:** absceso mayor de **5 cm**, en zona difícil de drenar (cara, mano, genitales), si **no mejora solo con el drenaje**, si hay **varios**, o si el paciente está **inmunodeprimido**.',
    '**Si se da, vía oral:** amoxicilina-clavulanato o cefalexina.',
    '**Si hay riesgo de SARM** (inmunodeprimido, contacto con SARM en el último año, antibiótico reciente, o no responde): **añadir** trimetoprima-sulfametoxazol, doxiciclina o minociclina.',
    '**Alérgico a los betalactámicos:** clindamicina.'],
   'fuente': f'{WSES}'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico? (celulitis)', 'items': [
    '**Celulitis típica (sin pus):** amoxicilina-clavulanato o cefalexina por vía oral. Hospitalizado: cefazolina o amoxicilina-clavulanato EV.',
    '**Con riesgo de SARM, o si es grave o no responde:** añadir trimetoprima-sulfametoxazol, doxiciclina o minociclina (oral); vancomicina o linezolid (EV). Si hay riesgo de gramnegativos o es muy grave: piperacilina-tazobactam.',
    '**Alérgico a los betalactámicos:** clindamicina.',
    '**Celulitis con pus** (absceso con celulitis): **drenaje** como tratamiento principal y, en general, **antibiótico** además. Si en la zona **más del 10%** de los *S. aureus* son SARM, o el paciente tiene riesgo, el esquema incluye cobertura de SARM.',
    '**Cuidado:** trimetoprima-sulfametoxazol y doxiciclina **no cubren estreptococos**; por eso, en la celulitis sin pus, no se usan solos.',
    '**Hemocultivo y cultivo** no ayudan de rutina; se piden en inmunodeprimidos, formas graves o si no responde.'],
   'fuente': f'{WSES}'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    '**5 días**; se puede alargar a **7-10 días** si a los 5 días los síntomas no se resolvieron.',
    '**Erisipela** (placa roja elevada con borde bien marcado, casi siempre por estreptococos): también **5 días**, hasta 10 si no resuelve.',
    'Del **absceso**: el antibiótico (si se da) también **5 días**, y se puede llegar a 7-10 si no hay respuesta.'],
   'fuente': f'{WSES}'},
  {'tipo': 'perla', 'texto': '**Absceso = drenar.** El antibiótico solo no cura un absceso: un absceso tratado solo con antibiótico, sin drenaje, puede quedar como una bolsa de pus estéril rodeada de fibrosis. Además, si **reaparece en el mismo sitio**, hay que buscar una causa local (quiste pilonidal, hidradenitis, cuerpo extraño).',
   'fuente': f'{WSES}; {G}, cap. 9, p. 74 (pdf 107) (las infecciones no necrosantes se tratan con antibiótico o solo drenaje)'},
  {'tipo': 'perla', 'texto': 'Si el paciente con "celulitis" tiene **dolor desproporcionado** o intenso en una zona, **hipotensión** o **falla de órganos**, **piensa en infección necrosante** (ver el tema siguiente), no en celulitis simple.',
   'fuente': f'{S}, cap. 11, p. 226 (pdf 250); {G}, cap. 81, p. 781 (pdf 814)'},
  {'tipo': 'qa', 'items': [
    ['Absceso de 2 cm en una mujer sana, sin fiebre. ¿Antibiótico?', '**No hace falta**: **incisión y drenaje** bastan. El antibiótico es para abscesos mayores de 5 cm, zonas difíciles, inmunodeprimidos, varios o sin respuesta.'],
    ['¿Qué germen causa el absceso de piel?', '***Staphylococcus aureus***, incluido **SARM** de la comunidad.'],
    ['¿Qué antibiótico oral cubre SARM?', 'Trimetoprima-sulfametoxazol, doxiciclina, minociclina, clindamicina o linezolid.'],
    ['¿Y por vía EV para SARM?', '**Vancomicina** o linezolid.'],
    ['¿Cuánto dura el tratamiento de una celulitis?', '**5 días**, y hasta 7-10 si a los 5 días no mejoró.']],
   'fuente': f'{WSES}'},
 ]},

 # ------------------------------------------------------------------ 3
 {'id': 'infecciones-necrosantes', 'titulo': 'Infecciones necrosantes de partes blandas (fascitis necrosante y gangrena de Fournier)', 'bloques': [
  {'tipo': 'p', 'texto': 'Son infecciones de la piel y partes blandas que **avanzan muy rápido** y producen **necrosis** de la dermis, el subcutáneo, la fascia o el músculo. La **gangrena de Fournier** es la que afecta el **periné y los genitales**. Mortalidad alta (entre **10 y 40%** según los libros). **Gérmenes:** la mayoría (**70-80%**) son **polimicrobianas** (aerobios y anaerobios juntos, tipo I). Las monomicrobianas (tipo II) son por **estreptococo del grupo A** (*S. pyogenes*), con o sin *S. aureus*; y por *Clostridium* (rara hoy).',
   'fuente': f'{S}, cap. 11, p. 225 (pdf 249); {A}, p. 200-201 (pdf 229) y p. 403 (pdf 431); {G}, cap. 81, p. 779-782 (pdf 812-814) y cap. 9, p. 74 (pdf 107)'},
  {'tipo': 'lista', 'titulo': 'Cómo sospecharla', 'items': [
    '**Dolor desproporcionado** para lo que se ve en la piel.',
    'Enrojecimiento, calor y dolor están en el **90%**, pero también en una celulitis simple.',
    '**Crepitación, ampollas y necrosis de piel** son muy específicas, pero aparecen en **menos del 40%** (son tardías).',
    '**Hipotensión, falla de órganos, hiponatremia, hiperglucemia inesperada:** deben hacer sospechar.',
    '**TC:** el gas en los tejidos blandos es el hallazgo más específico. **No hay que retrasar la cirugía** por esperar imágenes.',
    '**Exploración quirúrgica local:** si la **disección con el dedo** despega el subcutáneo más de 1 cm (la prueba del "empujón"), o hay tejido grisáceo o líquido "como agua de fregar", el hallazgo es positivo y se indica **desbridamiento amplio** en quirófano.'],
   'fuente': f'{S}, cap. 11, p. 226 (pdf 250); {G}, cap. 9, p. 75 (pdf 108); {A}, p. 403 (pdf 431)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**Empezar en cuanto se sospecha**, sin esperar el cultivo.',
    'Debe ser de **amplio espectro**: cubrir grampositivos, **gramnegativos**, **anaerobios** y **SARM**.',
    '**Se añade clindamicina** (los autores de Sabiston la agregan siempre): neutraliza las **toxinas** del estreptococo y de *Clostridium*. El linezolid tiene el mismo efecto.',
    '**Esquema del libro (comunidad, paciente inmunocompetente):** vancomicina o daptomicina **+ clindamicina +** ceftriaxona, o piperacilina-tazobactam, o un carbapenem.',
    '**Inmunodeprimido, infección de hospital o antibiótico reciente:** vancomicina o daptomicina para grampositivos; para gramnegativos, cefepima o piperacilina-tazobactam, y si hay muchos BLEE, imipenem o meropenem.',
    'Luego se **reduce a uno o dos antibióticos** cuando el paciente mejora y llega el cultivo.',
    '**Gangrena de Fournier:** casi siempre polimicrobiana; se empieza con un esquema que cubra grampositivos, gramnegativos y anaerobios.'],
   'fuente': f'{S}, cap. 11, p. 227 (pdf 251); {G}, cap. 9, p. 76 (pdf 108) y cap. 81, p. 783-784 (pdf 816); {WSES}'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo? y ¿qué hacer después?', 'items': [
    '**No hay ensayos** que fijen cuánto dura. La regla: continuar **hasta que ya no necesite más desbridamientos**, haya **mejoría clínica** y lleve **48-72 horas sin fiebre**.',
    '**Segunda revisión en quirófano** a las **12-48 horas** (o antes si empeora) y **repetir** hasta que casi no haya tejido que quitar. Muchos pacientes necesitan más de una cirugía, cada 24-48 horas.',
    '**Fournier:** evitar que las heces contaminen la herida del periné (tubo de silicona o, si hace falta, **colostomía**). Mandar cultivo del tejido.',
    'Después: **curación con vacío** (presión negativa) y **reconstrucción** (injerto de piel) en 2-4 semanas.'],
   'fuente': f'{G}, cap. 9, p. 75-76 (pdf 108) y cap. 81, p. 783-784 (pdf 816); {S}, cap. 11, p. 227 (pdf 251); {WSES}'},
  {'tipo': 'perla', 'texto': '**El pilar del tratamiento es la cirugía**: **desbridar todo el tejido necrótico** hasta tejido sano, **sin esperar**. Los antibióticos **por sí solos no curan**. La mortalidad sube si la cirugía se retrasa más de 24 horas.',
   'fuente': f'{S}, cap. 11, p. 226 (pdf 250); {G}, cap. 9, p. 75 (pdf 108); {A}, p. 403 (pdf 431)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuál es el tratamiento principal de la fascitis necrosante?', '**Desbridamiento quirúrgico urgente y completo**. El antibiótico es de apoyo.'],
    ['¿Por qué se añade clindamicina al esquema?', 'Porque **neutraliza toxinas** (estreptococo y *Clostridium*).'],
    ['¿Qué debe cubrir el antibiótico empírico?', '**Grampositivos, gramnegativos, anaerobios y SARM**.'],
    ['Paciente al que ya desbridaron en la UCI: sube el lactato y los leucocitos. ¿Qué haces?', '**Segunda revisión en quirófano**: sugiere que la infección sigue avanzando.'],
    ['¿Qué germen suele causar la fascitis tipo II?', '**Estreptococo del grupo A** (con o sin *S. aureus*).'],
    ['¿Por cuánto tiempo se dan los antibióticos?', 'Hasta que no haga falta desbridar más, el paciente mejore y lleve **48-72 horas sin fiebre**.']],
   'fuente': f'{S}, cap. 11, p. 225-227 (pdf 249-251); {A}, p. 403 (pdf 431); {G}, cap. 9, p. 76 (pdf 108)'},
 ]},

 # ------------------------------------------------------------------ 4
 {'id': 'pie-diabetico-infectado', 'titulo': 'Pie diabético infectado', 'bloques': [
  {'tipo': 'p', 'texto': 'La infección del pie diabético casi siempre empieza en una **úlcera** (sobre todo neuropática). **Gérmenes:** la mayoría de las infecciones son **polimicrobianas**; los más frecuentes son los **cocos grampositivos**, sobre todo **estafilococos**. En infecciones **crónicas** o ya tratadas se suman **bacilos gramnegativos**, y en heridas **isquémicas o con necrosis**, **anaerobios**. Cerca del **20%** de las infecciones moderadas o graves terminan en **amputación**.',
   'fuente': f'IDSA, guía de infección del pie diabético 2012 (PMID 22619242); {S}, cap. 69, p. 1937 (pdf 1961)'},
  {'tipo': 'lista', 'titulo': '¿Cuándo hay infección y qué tan grave es?', 'items': [
    '**Hay infección** si hay **al menos 2** de: hinchazón o induración, enrojecimiento de más de 0,5 cm, dolor, calor local o **pus**.',
    '**Leve:** solo piel y subcutáneo; enrojecimiento hasta **2 cm**.',
    '**Moderada:** enrojecimiento **mayor de 2 cm** o compromiso de estructuras más profundas (absceso, osteomielitis, artritis séptica, fascitis), **sin** respuesta sistémica.',
    '**Grave:** además hay **respuesta inflamatoria sistémica** (dos o más: temperatura mayor de 38 °C o menor de 36 °C, pulso mayor de 90, frecuencia respiratoria mayor de 20, leucocitos mayores de 12 000 o menores de 4 000).',
    'La **isquemia** empeora cualquier infección.'],
   'fuente': f'{S}, cap. 63, tabla de infección del pie (IDSA/PEDIS), p. 1773 (pdf 1797)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico? y ¿cuándo NO hace falta?', 'items': [
    '**Una úlcera sin signos de infección NO necesita antibiótico.**',
    'Si hay infección: **cultivo de tejido tomado después del desbridamiento** (aerobios y anaerobios).',
    '**Infección aguda y leve:** el tratamiento empírico puede apuntar solo a los **cocos grampositivos**.',
    '**Esquema más amplio** si el paciente tiene riesgo de gérmenes resistentes, o si la infección es **crónica, ya tratada o grave**.',
    'Los libros que revisé **no listan los antibióticos de primera elección y alternativas** del pie diabético infectado.'],
   'fuente': f'IDSA, guía de infección del pie diabético 2012 (PMID 22619242)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo? y ¿qué más se hace?', 'items': [
    '**Osteomielitis del pie diabético:** el diagnóstico ideal es con **cultivo e histología del hueso**. Se trata con **desbridamiento o resección del hueso** y/o antibiótico **prolongado**: la guía del IWGDF recomienda **4 a 6 semanas**; el tiempo suele contarse desde el **desbridamiento completo**.',
    'La mayoría de las infecciones del pie diabético necesitan **algo de cirugía**: desde desbridar hasta resecar o amputar.',
    'La herida debe estar bien **curada** y **descargada** (sin apoyar el peso). Un yeso de contacto total **no** se usa si hay infección u osteomielitis.',
    'Si el pie está **isquémico**, puede hacer falta **revascularizar**.',
    'Los libros que revisé **no dan los días** de antibiótico para la infección de piel y partes blandas del pie diabético.'],
   'fuente': f'IDSA, guía de infección del pie diabético 2012 (PMID 22619242); Uçkay et al., J Bone Jt Infect 2022 (PMID 35415069), que cita la guía IWGDF; {A}, p. 468 (pdf 496)'},
  {'tipo': 'perla', 'texto': 'En el pie diabético **el antibiótico no basta**: hace falta **desbridar, descargar el pie y revisar la circulación**. Una herida infectada más isquemia (enfermedad arterial periférica) aumenta el riesgo de amputación. Si hay **gangrena o necrosis** con signos sistémicos, piensa en **infección necrosante** (se trata con cirugía urgente).',
   'fuente': f'{S}, cap. 63, p. 1772-1773 (pdf 1796-1797) y cap. 69, p. 1937 (pdf 1961); {G}, cap. 81, p. 780 (pdf 812)'},
  {'tipo': 'qa', 'items': [
    ['Úlcera en el pie de un diabético, sin signos de infección. ¿Antibiótico?', '**No.** Se desbrida, se descarga y se cura.'],
    ['¿Cuándo se dice que una úlcera diabética está infectada?', 'Con **2 o más** signos: hinchazón, enrojecimiento, dolor, calor o **pus**.'],
    ['¿Cuándo se toma el cultivo?', '**Después del desbridamiento**, del tejido.'],
    ['¿Qué gérmenes causan la infección del pie diabético?', '**Polimicrobiana**: sobre todo estafilococos; en crónicas, también gramnegativos; en necrosis o isquemia, anaerobios.'],
    ['¿Cuánto dura el antibiótico en la osteomielitis diabética?', 'Alrededor de **4-6 semanas** (junto con el control quirúrgico del hueso).']],
   'fuente': f'IDSA 2012 (PMID 22619242); Uçkay et al., J Bone Jt Infect 2022 (PMID 35415069)'},
 ]},

 # ------------------------------------------------------------------ 5
 {'id': 'mordeduras', 'titulo': 'Mordeduras de animal y humanas', 'bloques': [
  {'tipo': 'p', 'texto': 'La **infección** es la complicación principal: **3-18%** de las mordeduras de perro y cerca de **50%** de las de gato. Las heridas infectadas tienen **aerobios y anaerobios** (en promedio 5 gérmenes por cultivo). Los más frecuentes son ***Pasteurella*** (en **50%** de las mordeduras de perro y **75%** de las de gato), *Staphylococcus*, *Streptococcus* y anaerobios. En la **mordedura humana** se suma ***Eikenella corrodens***.',
   'fuente': f'{S}, cap. 21, p. 511 (pdf 535); {A}, p. 237 (pdf 265)'},
  {'tipo': 'lista', 'titulo': '¿Se da antibiótico o no?', 'items': [
    '**Lo más importante para prevenir la infección es limpiar la herida pronto** (irrigar y desbridar).',
    '**Sí se recomienda antibiótico preventivo** en mordeduras de **riesgo alto**: **mano, muñeca o pie**; heridas **punzantes** (como las del gato); tejido aplastado que no se puede desbridar; sobre una articulación; paciente mayor de 50 años, diabético, alcohólico, asplénico, inmunodeprimido, con corticoides, con válvula o articulación protésica.',
    '**Mordeduras de gato:** hacen heridas punzantes y **necesitan antibiótico**.',
    '**Mordedura de perro de riesgo bajo:** el antibiótico **no mejora** el resultado, salvo que esté en la mano o el pie.',
    'Paciente que llega **más de 24 horas** después **sin signos de infección**: **no necesita** antibiótico preventivo.',
    '**No se hacen cultivos** de heridas no infectadas; solo de las infectadas.'],
   'fuente': f'{S}, cap. 21, cuadro 21.1 y texto, p. 510-511 (pdf 534-535); {WSES}'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    'Debe cubrir **Staphylococcus, Streptococcus, anaerobios** y ***Pasteurella*** (perro y gato) o ***Eikenella*** (humana).',
    '**De elección:** **amoxicilina-clavulanato**.',
    '**Alternativas:** cefalosporina de 2.ª generación (cefoxitina) o penicilina más una cefalosporina de 1.ª generación.',
    '**Alérgico a la penicilina:** **clindamicina + trimetoprima-sulfametoxazol**.',
    '**Infección grave:** se hospitaliza y se da antibiótico **EV**: piperacilina-tazobactam o ampicilina-sulbactam. Alérgico a penicilina: clindamicina con una fluoroquinolona o con trimetoprima-sulfametoxazol, y/o doxiciclina.',
    '**Mordedura humana en la mano ("puñetazo"):** lesión grave frecuente; **lavar, explorar** (con la mano abierta y cerrada, por el tendón extensor), **desbridar**. Si es profunda o está infectada y se ve **después de 24 h**: **quirófano** y antibiótico **EV**.'],
   'fuente': f'{S}, cap. 21, p. 510-512 (pdf 534-536)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    '**Prevención en mordeduras de riesgo** (heridas moderadas o graves, aplastamiento, edema, mano o cerca de hueso o articulación, paciente comprometido): **3-5 días**.',
    '**Infección ya instalada:** **5 días**; se puede llegar a **7-10 días** si no hay mejoría a los 5.',
    'Toda mordedura se **vuelve a revisar** al cabo de 1 o 2 días.'],
   'fuente': f'{WSES}; {S}, cap. 21, p. 511 (pdf 535)'},
  {'tipo': 'lista', 'titulo': 'Cómo se maneja la herida (cierre)', 'items': [
    '**Cabeza y cuello** tratados en las primeras 24 h: se puede **cerrar** (poca infección y buen resultado estético).',
    '**Brazos, piernas, tronco de bajo riesgo:** cierre solo en las **6-12 h** siguientes.',
    '**Heridas punzantes:** **no se suturan**. **Manos y pies:** se dejan **abiertos** al inicio.',
    'Heridas propensas a infección (más de 24 h): vendaje húmedo y cierre a los **3-5 días**.',
    '**Tétanos:** hay que revisar y actualizar la vacuna.'],
   'fuente': f'{S}, cap. 21, p. 510-511 (pdf 534-535)'},
  {'tipo': 'perla', 'texto': '**Primera elección en casi toda mordedura: amoxicilina-clavulanato.** Cubre los gérmenes de la boca del animal (*Pasteurella*, estreptococos, estafilococos y anaerobios). Mano, gato y paciente de riesgo = sí hay que dar antibiótico.',
   'fuente': f'{S}, cap. 21, p. 511 (pdf 535)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué germen se asocia a mordedura de perro y de gato?', '***Pasteurella*** (*multocida*, *canis*).'],
    ['¿Y a la mordedura humana?', '***Eikenella corrodens***, además de estreptococos, estafilococos y anaerobios.'],
    ['¿Antibiótico de elección?', '**Amoxicilina-clavulanato**.'],
    ['Alérgico a la penicilina, ¿qué das?', '**Clindamicina + trimetoprima-sulfametoxazol**.'],
    ['¿Qué es lo más importante para prevenir la infección y la rabia?', '**Limpiar la herida pronto**.'],
    ['Mordedura de perro en la mano, ¿qué haces?', 'Se **deja abierta**, se limpia, se desbrida, se **inmoviliza y eleva** la mano y se da **antibiótico preventivo** (alto riesgo).']],
   'fuente': f'{S}, cap. 21, p. 510-512 (pdf 534-536)'},
 ]},

 # ------------------------------------------------------------------ 6
 {'id': 'fracturas-expuestas', 'titulo': 'Fracturas expuestas, heridas traumáticas y tétanos', 'bloques': [
  {'tipo': 'p', 'texto': 'Una fractura es **abierta (expuesta)** cuando una herida comunica el hueso con el exterior. La **contaminación del hueso** puede terminar en **osteomielitis**. El riesgo de infección **sube con el grado de Gustilo-Anderson**: **0-2%** en grado I, **2-10%** en grado II y **10-50%** en grado III (el IIIC tiene la tasa más alta).',
   'fuente': f'{S}, cap. 19, p. 457 y 442 (pdf 481 y 466)'},
  {'tipo': 'tabla', 'cols': ['Grado de Gustilo', 'Qué es', 'Antibiótico (tabla del libro)'],
   'filas': [
    ['**I**', 'Herida menor de **1 cm**, limpia; contusión muscular mínima; fractura simple', 'Cefalosporina de 1.ª generación (cefazolina)'],
    ['**II**', 'Laceración mayor de **1 cm** con daño moderado de partes blandas', 'Cefalosporina de 1.ª generación **± aminoglucósido**'],
    ['**III**', 'Daño **extenso** de partes blandas (músculo, piel, nervios y vasos); alta energía; contaminación (por ejemplo animal)', 'Cefalosporina de 1.ª generación **+ aminoglucósido + penicilina G**'],
    ['**IIIA**', 'Laceración extensa, el hueso **sí queda cubierto**; fractura segmentaria; arma de fuego', 'Igual que grado III'],
    ['**IIIB**', 'Daño extenso con **hueso expuesto** y desprendimiento del periostio; necesita **cobertura de partes blandas**; contaminación masiva', 'Igual que grado III'],
    ['**IIIC**', 'Cualquier fractura abierta con **lesión vascular que requiere reparación**', 'Igual que grado III']],
   'fuente': f'{S}, cap. 19, tabla 19.4, p. 457 (pdf 481)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico? y ¿cuándo?', 'items': [
    '**Lo más importante es dar el antibiótico temprano:** dentro de la **primera hora** de llegar a emergencia (algunos centros lo empiezan antes, en la ambulancia).',
    '**Todos los grados** reciben **cobertura contra grampositivos**, normalmente **cefazolina**.',
    '**Grados II y III:** la práctica estándar es **añadir un aminoglucósido** para gramnegativos. Un estudio mostró que **piperacilina-tazobactam** funciona igual de bien que el aminoglucósido (que daña el riñón).',
    'En el protocolo de los autores del capítulo: **grado bajo (I-II)** cefazolina; **grado alto (IIIA/B/C)** **vancomicina + cefepima** (usan vancomicina porque en su región el SARM de la comunidad ronda el 40%). El protocolo de cada hospital depende de los gérmenes de la zona.',
    '**Contaminación con tierra:** se añade **penicilina**. **Contaminación en agua de mar:** **levofloxacino**. **Herida de bala que atraviesa el colon** hasta columna o pelvis: vancomicina + cefepima + **metronidazol**.'],
   'fuente': f'{S}, cap. 19, p. 457-459 y tabla 19.5 (pdf 481-483)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'Hay **controversia**. Práctica común: **24 horas después del cierre** de la herida, o 48 horas entre desbridamientos.',
    'Dos guías coinciden: **24 h tras el cierre** en grado I y **48-72 h** en grado III. En grado II, una dice 24 h y la otra 48 h.',
    'En el protocolo de los autores: **48 horas** desde la presentación y **24 horas** después de la cirugía posterior; **7 días** en la herida de bala transcolónica.',
    'Dar más de 72 horas en la IIIA preocupa por la **resistencia**.'],
   'fuente': f'{S}, cap. 19, p. 458-459 y tabla 19.5 (pdf 482-483)'},
  {'tipo': 'lista', 'titulo': 'Lo demás del tratamiento (lo que más pesa)', 'items': [
    '**Desbridar** el tejido sin vida y la suciedad. El plazo clásico de **6 horas** ya no se sostiene: se hace como **urgencia relativa** (el protocolo de los autores dice 6-24 h).',
    '**Irrigar** con suero salino: **3-6 litros** en grado bajo y **9 litros** en grado alto (protocolo de los autores).',
    '**Estabilizar** la fractura (fijación externa o interna según el caso) y **cubrir las partes blandas** en los primeros 7 días si hace falta.',
    '**Perlas de antibiótico** (tobramicina o vancomicina) en el hueso entre desbridamientos: más antibiótico en el sitio y menos toxicidad.',
    'Se aplica **profilaxis antitetánica** desde la atención en emergencia.'],
   'fuente': f'{S}, cap. 19, p. 458-459 y tabla 19.5 (pdf 482-483); cap. 19, p. 447 (pdf 471)'},
  {'tipo': 'lista', 'titulo': 'Heridas traumáticas (sin fractura)', 'items': [
    'Una **herida traumática reciente y abierta** cuenta como **herida contaminada** (clase III). Una **herida traumática antigua con tejido muerto**, o con infección, es **sucia-infectada** (clase IV).',
    'Para estas heridas **sin fractura**, los libros que revisé **no dan un esquema propio de antibiótico**.'],
   'fuente': f'{S}, cap. 11, tabla 11.2, p. 225 (pdf 249)'},
  {'tipo': 'tabla', 'cols': ['Vacunas previas con toxoide tetánico', 'Herida limpia y menor', 'Todas las demás heridas'],
   'filas': [
    ['**Desconocidas o menos de 3 dosis**', 'Vacuna (Td o Tdap). **No** inmunoglobulina', 'Vacuna **+ inmunoglobulina antitetánica (TIG)**'],
    ['**3 o más dosis**', 'Vacuna **solo si pasaron más de 10 años** desde la última', 'Vacuna **solo si pasaron 5 años o más** desde la última. **No** TIG']],
   'fuente': f'{ACIP}, tabla 6'},
  {'tipo': 'lista', 'titulo': 'Tétanos: puntos para recordar', 'items': [
    '**"Todas las demás heridas"** son las contaminadas con **tierra, heces o saliva**, las **punzantes**, las **avulsiones**, y las producidas por **proyectiles, aplastamiento, quemaduras y congelación**.',
    'Si la persona tiene **VIH o inmunodeficiencia grave** y la herida está contaminada, recibe **TIG** aunque tenga el esquema completo.',
    'Si la historia de vacunas es **dudosa**, se considera que **no se vacunó**.',
    'Vacuna y TIG, si se dan juntas, van con **jeringas distintas** y en **sitios distintos**.',
    'El **tétanos** lo causa la toxina de ***Clostridium tetani*** (bacilo grampositivo anaerobio): produce rigidez, **trismus** y espasmos. El diagnóstico es **clínico**. Padecerlo **no da inmunidad**, así que igual hay que vacunar.'],
   'fuente': f'{ACIP}, tabla 6; {A}, p. 404-407 (pdf 432-435)'},
  {'tipo': 'perla', 'texto': 'En una fractura expuesta, **el antibiótico más temprano es lo que más pesa** (primera hora), junto con el **desbridamiento y la irrigación**. Siempre **cefazolina**; en grado II-III se **añade un aminoglucósido** (o piperacilina-tazobactam). Y **no olvides el tétanos**.',
   'fuente': f'{S}, cap. 19, p. 457-459 (pdf 481-483)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuándo se da el antibiótico en una fractura expuesta?', 'Lo **más temprano posible**, en la **primera hora** de la llegada a emergencia.'],
    ['¿Qué antibiótico en una fractura abierta grado I?', '**Cefazolina** (cefalosporina de 1.ª generación).'],
    ['¿Y en grado II o III?', 'Cefazolina **+ aminoglucósido** (la tabla del libro añade penicilina G en el grado III). También se ha probado piperacilina-tazobactam en lugar del aminoglucósido.'],
    ['¿Cuánto tiempo se da?', 'Alrededor de **24 h** tras el cierre en grado I y **48-72 h** en grado III.'],
    ['Herida con tierra en un paciente con 3 dosis de vacuna hace 7 años. ¿Tétanos?', 'Es una herida **no limpia**: necesita **vacuna** (pasaron más de 5 años); **no** necesita TIG.'],
    ['Herida con tierra en un paciente sin vacunas o que no sabe. ¿Qué le das?', '**Vacuna + inmunoglobulina antitetánica**, en jeringas y sitios distintos.']],
   'fuente': f'{S}, cap. 19, p. 457-459 (pdf 481-483); {ACIP}, tabla 6'},
 ]},

 # ------------------------------------------------------------------ 7
 {'id': 'quemaduras', 'titulo': 'Quemaduras', 'bloques': [
  {'tipo': 'p', 'texto': 'Una quemadura sin tratar se **coloniza rápido** de bacterias y hongos porque la piel ya no hace de barrera. Los gérmenes más frecuentes son ***S. aureus***, ***Pseudomonas*** y ***Klebsiella***. Con más de 100 000 gérmenes por gramo de tejido pueden **invadir** el tejido sano. Por eso se usan **antimicrobianos tópicos** (en crema o apósito) desde el inicio.',
   'fuente': f'{S}, cap. 20, p. 495-496 (pdf 519-520)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico? ¿Se dan antibióticos por vía sistémica?', 'items': [
    '**Los antibióticos EV profilácticos NO se recomiendan** en el paciente quemado: **crean gérmenes multirresistentes**.',
    '**En la lesión por inhalación**, el antibiótico profiláctico tampoco está indicado; solo si hay neumonía diagnosticada. Para una neumonía, el tratamiento empírico debe cubrir **SARM** y **gramnegativos** (sobre todo *Pseudomonas*).',
    '**Herida quemada infectada:** sí se da antibiótico sistémico.',
    '**Alrededor de la cirugía** (escisión e injerto): Sabiston sí da un papel a los antibióticos **perioperatorios**, y dice que son claramente útiles en quemaduras de **más del 30%** de superficie corporal.',
    'Lo principal para prevenir infección: **escisión temprana** del tejido quemado, **injerto**, y el **tópico** adecuado.'],
   'fuente': f'{A}, p. 234 (pdf 262); {S}, cap. 20, p. 494 (pdf 518), p. 496 (pdf 520) y p. 499 (pdf 523); {WSES}'},
  {'tipo': 'tabla', 'cols': ['Tópico', 'Qué cubre', 'Detalles útiles'],
   'filas': [
    ['**Sulfadiazina de plata** (1%)', 'Amplio espectro; **no es la mejor contra *Pseudomonas***', 'Indolora al aplicar; **no penetra la escara**; leucopenia transitoria a los 3-5 días; **evitar si hay alergia a sulfas**; puede retrasar la cicatrización'],
    ['**Acetato de mafenida** (11%)', 'Amplio; **buena contra *Pseudomonas* y *Enterococcus***; **penetra la escara**', '**Dolorosa**; es inhibidor de la anhidrasa carbónica: puede causar **acidosis metabólica**; por eso se reserva para quemaduras **pequeñas de espesor total**'],
    ['**Polimixina B + neomicina + bacitracina** (ungüento)', 'Sobre todo grampositivos (la polimixina cubre gramnegativos)', 'Transparente e indoloro: se usa en **cara**, sitios de injerto y quemaduras **pequeñas de espesor parcial**'],
    ['**Mupirocina**', 'Grampositivos, incluido **SARM**', 'Ungüento'],
    ['**Nistatina**', '**Hongos**', 'Se puede combinar con otros tópicos, **excepto mafenida** (se inactivan entre sí)'],
    ['**Nitrato de plata** (0,5%)', 'Solución', '**Tiñe** las zonas con las que toca'],
    ['**Apósitos con plata**', 'Amplio espectro', 'Se dejan **3 a 7 días**: menos cambios dolorosos']],
   'fuente': f'{S}, cap. 20, tabla 20.5, p. 495-496 (pdf 519-520); {A}, p. 234 (pdf 262)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'Las **pomadas** (como la sulfadiazina de plata) se cambian **todos los días**; los **apósitos con plata** se dejan **3 a 7 días**.',
    'Los libros **no dan un número de días** de antibiótico sistémico, porque la **profilaxis no se hace** de rutina. Si se da por infección o por cirugía, depende del caso.'],
   'fuente': f'{S}, cap. 20, p. 495-496 (pdf 519-520)'},
  {'tipo': 'lista', 'titulo': 'Tétanos en el quemado', 'items': [
    'Todo quemado de **más del 10%** de superficie corporal recibe **toxoide tetánico** (0,5 mL).',
    'Si **nunca se vacunó**, no está claro, o la última dosis fue hace **más de 10 años**: además, **inmunoglobulina antitetánica** (250 unidades).',
    'Para la guía ACIP, una quemadura cuenta como **"herida no limpia"**: ver la tabla de tétanos del tema de fracturas.'],
   'fuente': f'{S}, cap. 20, p. 492 (pdf 516); {ACIP}, tabla 6'},
  {'tipo': 'perla', 'texto': '**Al quemado NO se le da antibiótico EV profiláctico**: se usa un **antimicrobiano tópico** y se **escinde e injerta temprano**. El antibiótico sistémico se reserva para **infección establecida** (y, según Sabiston, alrededor de la cirugía en quemaduras grandes). Sulfadiazina de plata es la más usada; **mafenida penetra la escara** pero puede dar acidosis.',
   'fuente': f'{A}, p. 234 (pdf 262); {S}, cap. 20, p. 495-499 (pdf 519-523); {WSES}'},
  {'tipo': 'qa', 'items': [
    ['¿Se dan antibióticos EV profilácticos en el paciente quemado?', '**No**: crean gérmenes multirresistentes. Se usan **tópicos**.'],
    ['¿Qué tópico se usa más?', '**Sulfadiazina de plata**.'],
    ['¿Qué defecto tiene la sulfadiazina de plata?', 'No penetra la escara, cubre poco *Pseudomonas*, causa leucopenia transitoria y se evita si hay alergia a sulfas.'],
    ['¿Qué tópico penetra la escara?', '**Acetato de mafenida**; ojo: puede dar **acidosis metabólica**.'],
    ['¿Qué germen preocupa en las quemaduras?', '***Pseudomonas***, ***S. aureus*** y ***Klebsiella***.'],
    ['Quemado de 15% de superficie corporal sin vacuna antitetánica clara. ¿Qué le das?', '**Toxoide tetánico** más **inmunoglobulina antitetánica**.']],
   'fuente': f'{A}, p. 234 (pdf 262); {S}, cap. 20, p. 492-499 (pdf 516-523)'},
 ]},
]
