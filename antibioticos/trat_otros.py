# Tratamiento por enfermedad (cirugía general): sepsis, C. difficile, H. pylori,
# esplenectomía, absceso anorrectal e infecciones asociadas a la atención.
# Cada bloque lleva su fuente. Página impresa y, entre paréntesis, página del pdf.
S = 'Sabiston 21.ª ed.'
A = 'de Virgilio, ABSITE 3.ª ed.'
G = 'Giménez, Cirugía 2.ª ed.'

TEMAS = [

 # ------------------------------------------------------------------ 1. SEPSIS
 {'id': 'sepsis-shock-septico', 'titulo': 'Sepsis y shock séptico de origen quirúrgico', 'bloques': [
  {'tipo': 'p', 'texto': '**Sepsis** = infección con **disfunción de órganos** (puntaje SOFA de 2 o más). **Shock séptico** = sepsis que necesita **vasopresores** para mantener la presión arterial media (PAM) en **65 mmHg o más** y con **lactato mayor de 2 mmol/L**. Los **gérmenes dependen del foco** (abdomen, orina, pulmón, catéter, herida): por eso el antibiótico se elige según **de dónde viene la infección** y el antibiograma del hospital.',
   'fuente': f'{A}, p. 405 (pdf 433), Sepsis-3; {S}, cap. 22, p. 542 (pdf 566)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    'Antibióticos **EV de amplio espectro**, lo **más pronto posible**. En el **shock séptico**: en la **primera hora**.',
    'En sepsis **sin shock**, el ABSITE también dice **dentro de 1 hora**; Sabiston acepta **hasta 8 horas** si no hay shock (los libros no coinciden).',
    '**Cultivos ANTES** del antibiótico, **solo si no retrasa** el tratamiento.',
    'El esquema depende del **foco probable** y del **antibiograma local**. Los libros no fijan un solo esquema para todos.',
    '**Desescalar**: cuando llegan los cultivos y el antibiograma, se **reduce** a antibióticos más **estrechos** (a uno o dos).',
    '**No** se dan antibióticos "por si acaso" a quien no los necesita: aumenta la resistencia y el daño.',
    'Quitar los **dispositivos intravasculares** (catéteres) que puedan ser la fuente.'],
   'fuente': f'{A}, p. 398 (pdf 426) y p. 402 (pdf 430); {S}, cap. 11, p. 229 (pdf 253); cap. 22, p. 526 y 542 (pdf 550 y 566)'},
  {'tipo': 'lista', 'titulo': 'Qué más se hace además del antibiótico (guía Surviving Sepsis)', 'items': [
    '**Líquidos:** cristaloide, **30 mL/kg** en las primeras 3 horas; seguir mientras la hemodinamia mejore. Se prefieren **cristaloides** sobre coloides (albúmina).',
    '**PAM meta: 65 mmHg**; normalizar el **lactato**.',
    'Vasopresor de primera línea: **noradrenalina**. De segunda línea: vasopresina o adrenalina.',
    '**Hidrocortisona** si el shock no responde a líquidos ni a vasopresores.',
    '**No** se da bicarbonato si el pH es mayor de 7,15.'],
   'fuente': f'{A}, p. 397-398 (pdf 425-426) y p. 402 (pdf 430); {S}, cap. 11, p. 229 (pdf 253)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'Para la mayoría de las infecciones graves: **7 a 10 días**.',
    'La **procalcitonina** puede ayudar a **acortar** el tratamiento (importa la tendencia, no un solo valor).',
    'Infección intraabdominal **con la fuente ya controlada** (estudio STOP-IT): **4 días** de antibiótico después de la operación, igual de seguro que seguir hasta que se resuelvan fiebre, leucocitosis e íleo (unos 8 días).',
    'Ejemplo de examen: diverticulitis perforada con peritonitis purulenta, operación de Hartmann: antibiótico hasta el **día 4** del posoperatorio.'],
   'fuente': f'{A}, p. 398 (pdf 426) y p. 402 (pdf 430), pregunta 1 (Sawyer, STOP-IT, NEJM 2015)'},
  {'tipo': 'perla', 'texto': 'El **control de la fuente** es lo principal: drenar el absceso, resecar o reparar la víscera perforada, desbridar lo necrótico. Un absceso tiene pared y pH ácido, y el antibiótico **no entra bien**: sin drenaje no se cura solo con antibiótico. Hacerlo **lo más pronto posible**.',
   'fuente': f'{S}, cap. 11, p. 229 (pdf 253); cap. 22, p. 526 (pdf 550); {A}, p. 398 (pdf 426)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuándo se da el antibiótico en el shock séptico?', 'En la **primera hora**, de amplio espectro y por vía **EV**.'],
    ['¿Se esperan los cultivos para empezar?', '**No** se retrasa el antibiótico: los cultivos se toman **antes**, pero solo si no hay demora importante.'],
    ['¿Qué es "desescalar"?', 'Pasar a un antibiótico **más estrecho** cuando llegan el cultivo y el antibiograma.'],
    ['¿Qué es lo más importante además del antibiótico?', 'El **control de la fuente**, lo más pronto posible.'],
    ['Peritonitis operada con la fuente controlada: ¿cuántos días de antibiótico?', '**4 días** después de la operación (STOP-IT).'],
    ['¿Vasopresor de primera línea?', '**Noradrenalina**.']],
   'fuente': f'{A}, p. 397-398 (pdf 425-426) y p. 402 (pdf 430); {S}, cap. 11, p. 229 (pdf 253)'},
 ]},

 # ------------------------------------------------------------------ 2. C. DIFFICILE
 {'id': 'colitis-c-difficile', 'titulo': 'Colitis por Clostridioides difficile', 'bloques': [
  {'tipo': 'p', 'texto': '***Clostridioides difficile*** es un **bacilo grampositivo anaerobio**, formador de **esporas** y productor de **toxinas** (A y B). Es la **causa más frecuente de diarrea en el hospital**. Aparece cuando un **antibiótico altera la flora normal del colon**. Los que más la provocan: **cefalosporinas** (sobre todo 3.ª y 4.ª generación), **clindamicina**, **fluoroquinolonas**, penicilinas de amplio espectro y carbapenémicos. Puede salir hasta **3-4 semanas** después del antibiótico, incluso con **una sola dosis**. Se sospecha con **3 o más deposiciones líquidas en 24 horas**.',
   'fuente': f'{S}, cap. 12, p. 269 (pdf 293) y cap. 52, p. 1356 (pdf 1380); {A}, p. 125 (pdf 153)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    'Primero: **suspender el antibiótico que lo causó** (o reducirlo al mínimo) y dar **líquidos EV**.',
    'Se trata solo a los pacientes con **síntomas** (los colonizados sin síntomas no).',
    '**De elección: vancomicina por vía oral o fidaxomicina.** La guía 2021 que cita el ABSITE prefiere **fidaxomicina**; **vancomicina oral** es la alternativa.',
    '**Metronidazol** oral: solo si **no hay** vancomicina ni fidaxomicina y la enfermedad es **leve**.',
    '**Fulminante** (hipotensión o shock, íleo, megacolon): **vancomicina oral a dosis mayor + metronidazol EV**. Si hay **íleo**, se agrega vancomicina **rectal** (enema).',
    '**NO** dar antidiarreicos que frenan el intestino (antiperistálticos).',
    '**Gravedad** (IDSA): leucocitos de **15 000 o más** o creatinina de **1,5 o más** = grave.',
    '**Recurrencia:** se **cambia de fármaco** (si usó metronidazol, vancomicina; si usó vancomicina, fidaxomicina o vancomicina en esquema escalonado). Con **varias recurrencias**: **trasplante de microbiota fecal**.'],
   'fuente': f'{S}, cap. 12, p. 269-270 (pdf 293-294), cap. 52, p. 1356-1357 (pdf 1380-1381) y tabla 52.4; {A}, p. 125 (pdf 153) y p. 443 (pdf 471)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    '**Primer episodio: 10 días.**',
    'Fulminante: **al menos 10 días**, individualizado.',
    'No se repite la prueba de heces para "controlar" si el paciente **mejoró**: puede seguir positiva sin necesitar más tratamiento.'],
   'fuente': f'{S}, cap. 12, p. 270 (pdf 294) y cap. 52, tabla 52.4, p. 1357 (pdf 1381); {A}, p. 125 (pdf 153)'},
  {'tipo': 'lista', 'titulo': 'Cuándo interviene el cirujano', 'items': [
    'Peritonitis, **perforación** del colon, **isquemia**, síndrome compartimental abdominal, acidosis que empeora, sepsis o shock **a pesar del tratamiento médico**.',
    'Clásico: **colectomía abdominal total con ileostomía**.',
    'Opción más nueva: **ileostomía en asa** + **lavado del colon** con polietilenglicol + **vancomicina anterógrada** + metronidazol EV por 10 días.'],
   'fuente': f'{S}, cap. 12, p. 269-270 (pdf 293-294); cap. 52, p. 1357 (pdf 1381); {A}, p. 443 (pdf 471)'},
  {'tipo': 'lista', 'titulo': 'Prevención (lo que preguntan)', 'items': [
    '**Aislamiento de contacto**, habitación individual con baño propio.',
    'Lavado de manos con **agua y jabón**: las esporas **resisten el alcohol en gel**.',
    'Batas y guantes; limpieza de la sala con **esporicidas**.'],
   'fuente': f'{S}, cap. 12, p. 269 (pdf 293)'},
  {'tipo': 'perla', 'texto': 'Lo primero es **suspender el antibiótico culpable**. El tratamiento es **vancomicina oral o fidaxomicina por 10 días**; el **metronidazol ya no es de primera línea** (solo si no hay otra opción y es leve).',
   'fuente': f'{S}, cap. 12, p. 269 (pdf 293); cap. 52, tabla 52.4 (pdf 1381); {A}, p. 125 (pdf 153)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué antibióticos provocan más colitis por C. difficile?', '**Clindamicina**, **cefalosporinas** (3.ª y 4.ª generación), **fluoroquinolonas** y penicilinas de amplio espectro; en realidad casi cualquiera.'],
    ['¿Tratamiento del primer episodio?', '**Vancomicina oral** o **fidaxomicina** por **10 días**, y suspender el antibiótico causante.'],
    ['¿Y el metronidazol?', 'Solo si no hay vancomicina ni fidaxomicina y es un caso **leve**. En el **fulminante** se **agrega** a la vancomicina, por vía **EV**.'],
    ['¿Por qué no basta el gel de alcohol?', 'Porque las **esporas resisten el alcohol**: se lavan las manos con **agua y jabón**.'],
    ['Colitis fulminante que empeora con tratamiento: ¿qué se hace?', 'Cirugía: **colectomía total con ileostomía**, o ileostomía en asa con lavado de colon y vancomicina.'],
    ['¿Qué se hace en recurrencias repetidas?', '**Trasplante de microbiota fecal**.']],
   'fuente': f'{S}, cap. 12, p. 269-270 (pdf 293-294); cap. 52, p. 1356-1357 (pdf 1380-1381); {A}, p. 125 (pdf 153)'},
 ]},

 # ------------------------------------------------------------------ 3. H. PYLORI
 {'id': 'ulcera-peptica-h-pylori', 'titulo': 'Úlcera péptica: erradicación de Helicobacter pylori', 'bloques': [
  {'tipo': 'p', 'texto': 'La **enfermedad ulcerosa péptica** se ve hoy como una **enfermedad infecciosa**: el germen es ***Helicobacter pylori***. Tratar solo el ácido cura la úlcera, pero **erradicar la bacteria evita que vuelva**: con erradicación la **recidiva es de alrededor del 2%** (y la cicatrización inicial, 90%).',
   'fuente': f'{S}, cap. 49, p. 1210 (pdf 1234)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    'El tratamiento combina **antibióticos + un inhibidor de la bomba de protones (IBP)**.',
    '**Terapia triple** = IBP + **claritromicina** + **amoxicilina**. Es la de elección si **no** hay riesgo de resistencia a macrólidos y **no** es alérgico a la penicilina.',
    '**Alérgico a la penicilina:** se cambia la amoxicilina por **metronidazol**.',
    '**Riesgo de resistencia a macrólidos** (antes tomó un macrólido como la claritromicina, o en la zona la resistencia a claritromicina es mayor de **15%**): **terapia cuádruple con bismuto** = IBP + **bismuto** + **tetraciclina** + **metronidazol**.',
    'El libro menciona también otros esquemas de primera línea (por ejemplo, terapia concomitante o triple con levofloxacino) según el caso.',
    'Efectos adversos habituales (leves): diarrea, náuseas, vómitos, erupción y mal sabor.'],
   'fuente': f'{S}, cap. 49, p. 1210 y cuadro 49.1 (pdf 1234)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo? Y después, ¿qué?', 'items': [
    'Terapia triple: **14 días**.',
    'Terapia cuádruple con bismuto: **10 a 14 días**.',
    '**Confirmar la erradicación 4 a 6 semanas después**: **prueba del aliento con urea** (la mejor), antígeno en heces o endoscopia con biopsia. La **serología no sirve** (queda positiva aunque se haya curado).',
    'Cerca del **20%** no responde al primer esquema (hay cepas resistentes): se repite con **otro esquema** de antibióticos.',
    'IBP de **mantenimiento** si la úlcera es grande (mayor de 2 cm), resistente o frecuente, si falló la erradicación o si debe seguir tomando AINE.'],
   'fuente': f'{S}, cap. 49, p. 1210 (pdf 1234); {A}, p. 101 (pdf 129), pregunta 23'},
  {'tipo': 'perla', 'texto': 'Se **erradica el H. pylori** a todo paciente con úlcera **con la bacteria presente**; el esquema clásico es **IBP + claritromicina + amoxicilina por 14 días**, y se **comprueba** después con la **prueba del aliento con urea**. Además, en el **linfoma MALT gástrico** de bajo grado el primer tratamiento es **erradicar H. pylori** (la cirugía casi no se usa).',
   'fuente': f'{S}, cap. 49, p. 1210 (pdf 1234); {A}, p. 101 (pdf 129) y p. 424 (pdf 452)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué lleva la terapia triple?', '**IBP + claritromicina + amoxicilina**, por **14 días**.'],
    ['Paciente alérgico a la penicilina: ¿qué cambia?', 'La amoxicilina se cambia por **metronidazol**.'],
    ['¿Cuándo se usa la terapia cuádruple?', 'Cuando hay riesgo de resistencia a **macrólidos**: **IBP + bismuto + tetraciclina + metronidazol**, 10 a 14 días.'],
    ['¿Cómo se confirma que se erradicó?', 'Con la **prueba del aliento con urea**, 4 a 6 semanas después.'],
    ['¿Por qué se erradica y no solo se baja el ácido?', 'Porque erradicar **evita la recidiva** (alrededor de 2%).']],
   'fuente': f'{S}, cap. 49, p. 1210 (pdf 1234); {A}, p. 101 (pdf 129)'},
 ]},

 # ------------------------------------------------------------------ 4. ESPLENECTOMIA
 {'id': 'esplenectomia-vacunas-sepsis', 'titulo': 'Esplenectomía: vacunas y sepsis fulminante postesplenectomía', 'bloques': [
  {'tipo': 'p', 'texto': 'Sin bazo el paciente no defiende bien contra bacterias **encapsuladas**: ***Streptococcus pneumoniae*** (neumococo, **50-90%** de los casos), ***Neisseria meningitidis*** (meningococo) y ***Haemophilus influenzae***. La **infección masiva postesplenectomía (IPEM)** empieza como un **cuadro parecido a la gripe** y en **24-48 horas** puede terminar en shock, coagulación intravascular y muerte. **Mortalidad: 40 a 50%.** Puede aparecer **años después** de la operación. Riesgo mayor en talasemia mayor, anemia falciforme, linfoma e inmunodepresión; la esplenectomía por **trauma** es la de **menor riesgo**.',
   'fuente': f'{S}, cap. 57, p. 1579 (pdf 1603); {A}, p. 66 (pdf 94)'},
  {'tipo': 'lista', 'titulo': 'Vacunas (lo más preguntado)', 'items': [
    '**Neumococo:** vacuna conjugada (PCV13) y **8 semanas después** la de polisacárido (PPSV23); **repetir PPSV23 a los 5 años**.',
    '***Haemophilus influenzae* tipo b** (Hib): una vez.',
    '**Meningococo:** conjugada tetravalente (**MenACWY**), repetir **cada 5 años**, y la del **serogrupo B** (MenB).',
    '**Gripe cada año**, y las del calendario del adulto (tétanos-difteria-tos ferina, sarampión-paperas-rubéola, varicela, entre otras).',
    '**Cuándo:** si la cirugía es **programada**, **al menos 2 semanas antes** (idealmente 10-12 semanas antes). Si es de **urgencia**, **14 días después** de operar o **al alta** (lo que ocurra primero).',
    'Se recomienda **revacunar** a los 2-6 años y medir los títulos de anticuerpos del neumococo.'],
   'fuente': f'{S}, cap. 57, p. 1579-1580 (pdf 1603-1604) y tabla 57.1; {A}, p. 65-66 (pdf 93-94)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**Profilaxis diaria con antibiótico oral:** de elección **amoxicilina** o **penicilina oral**. Si es **alérgico**, un **macrólido**.',
    'Hay **controversia** sobre dar profilaxis diaria a todos: se han visto IPEM en pacientes que la tomaban. La vacuna y la educación del paciente son lo esencial.',
    'Otra opción: **antibiótico de reserva** para llevar (adultos): **amoxicilina + clavulanato**; si es alérgico, macrólidos o quinolonas. Se toma si aparece fiebre o escalofríos y no hay atención médica inmediata.',
    '**Fiebre o escalofríos en un paciente sin bazo = urgencia:** **antibiótico empírico agresivo e inmediato, aun sin cultivos**.',
    'Tratamiento de la IPEM según el ABSITE: **cefalosporinas de 3.ª generación**.'],
   'fuente': f'{S}, cap. 57, p. 1580 (pdf 1604); {A}, p. 66 (pdf 94)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo la profilaxis?', 'items': [
    'No hay una duración única. La guía australiana citada por Sabiston: en **niños**, hasta los **16 años** o, como mínimo, hasta los **5 años** de edad o **3 años** después de la esplenectomía; **de por vida** si hay inmunodeficiencia.',
    'En enfermedad de células falciformes no hubo diferencia en sepsis al suspender la profilaxis pasados **5 años**.'],
   'fuente': f'{S}, cap. 57, p. 1580 (pdf 1604)'},
  {'tipo': 'perla', 'texto': 'Vacunar contra **neumococo, meningococo y H. influenzae** (los tres **encapsulados**), idealmente **2 semanas antes** de la esplenectomía programada. Y recordar que **fiebre en un esplenectomizado = antibiótico inmediato**, sin esperar cultivos.',
   'fuente': f'{S}, cap. 57, p. 1579-1580 (pdf 1603-1604); {A}, p. 65-66 (pdf 93-94)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué gérmenes causan la sepsis postesplenectomía?', 'Bacterias **encapsuladas**: **neumococo** (el más frecuente), **meningococo** y ***H. influenzae***.'],
    ['¿Qué vacunas necesita?', '**Neumococo**, **meningococo** y **Hib**; además gripe anual.'],
    ['¿Cuándo se vacuna?', '**2 semanas antes** si es programada; si es de urgencia, **2 semanas después** o al alta.'],
    ['¿Qué haces si un esplenectomizado llega con fiebre?', '**Antibiótico empírico ya**, aunque no haya cultivos.'],
    ['¿Qué esplenectomía tiene menor riesgo de IPEM?', 'La de **trauma**.']],
   'fuente': f'{S}, cap. 57, p. 1579-1580 (pdf 1603-1604); {A}, p. 65-66 (pdf 93-94)'},
 ]},

 # ------------------------------------------------------------------ 5. ABSCESO ANORRECTAL
 {'id': 'absceso-anorrectal', 'titulo': 'Absceso perianal y anorrectal (incluido el neutropénico)', 'bloques': [
  {'tipo': 'p', 'texto': 'Lo más común es el **absceso criptoglandular**: se **obstruyen las glándulas anales** que desembocan a la altura de la **línea dentada**, se infectan y forman un absceso. Se extiende como **perianal**, **isquiorrectal**, interesfinteriano o supraelevador. Cerca del **10%** nace de otras causas (Crohn, trauma, VIH, enfermedades de transmisión sexual, radioterapia, cuerpo extraño). Dolor anal **palpitante**, hinchazón y enrojecimiento. Los libros revisados **no detallan qué gérmenes** lo producen.',
   'fuente': f'{S}, cap. 53, p. 1408-1409 (pdf 1432-1433); {A}, p. 143 (pdf 171)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**El tratamiento es DRENAR** (incisión y drenaje). **Todo absceso anorrectal se drena.**',
    'Un absceso **bien drenado** por lo general **NO necesita antibiótico**: no acorta la curación ni baja las recidivas.',
    '**Sí considerar antibiótico** si hay: **inmunodepresión**, **diabetes**, **celulitis extensa**, **prótesis** o enfermedad **valvular/cardíaca** de alto riesgo, o signos de infección sistémica.',
    'Error frecuente: llamarlo "celulitis" cuando hay dolor y enrojecimiento **sin fluctuación**. Casi siempre es un absceso **más profundo**: necesita **drenaje**, y el antibiótico solo suele ser insuficiente. Si hay duda: **TC pélvica** o **examen bajo anestesia**.',
    '**Paciente con VIH** (sin neutropenia): se maneja como cualquier otro, con **incisión y drenaje**; el ABSITE señala que en estos pacientes **sí se usan antibióticos** aunque el drenaje sea adecuado, con cultivo de la herida.'],
   'fuente': f'{S}, cap. 53, p. 1408-1409 (pdf 1432-1433); {A}, p. 143 (pdf 171) y p. 406 (pdf 434), pregunta 16'},
  {'tipo': 'lista', 'titulo': 'Paciente neutropénico o muy inmunodeprimido', 'items': [
    'Al no poder inflamarse, puede tener una **infección perianal grave SIN absceso** visible (ni fluctuación): solo **induración** y mucho dolor.',
    '**Antibióticos EV de amplio espectro** y vigilancia estrecha.',
    '**Sin fluctuación:** bastan los **antibióticos EV solos** (es la respuesta correcta del ABSITE).',
    '**Si no mejora** o aparece **fluctuación**: **examen bajo anestesia** para buscar y **drenar** el absceso.',
    '**Biopsiar** las zonas de induración (descartar infiltración por **leucemia**) y **cultivar** para elegir el antibiótico.',
    'El **desbridamiento amplio** de la zona perianal **no** está indicado para un absceso perianal.'],
   'fuente': f'{A}, p. 153-154 (pdf 181-182), pregunta 20; {S}, cap. 53, p. 1417 (pdf 1441)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo? Y después del drenaje', 'items': [
    'Los libros revisados **no dan una duración fija** del antibiótico cuando se indica.',
    'Después del drenaje: baños de asiento tibios, fibra y analgésicos. El drenaje continúa **1 a 2 semanas** y la herida cicatriza en unas **6 semanas**.',
    '**Seguimiento quirúrgico:** el absceso reaparece en cerca del **10%** y puede quedar una **fístula anal crónica** (Sabiston: **hasta 50%**; ABSITE: **cerca de 30%**: las cifras no coinciden).'],
   'fuente': f'{S}, cap. 53, p. 1409 (pdf 1433); {A}, p. 143 (pdf 171)'},
  {'tipo': 'perla', 'texto': 'En el absceso anorrectal **lo principal es el drenaje**, no el antibiótico. La excepción clásica es el **paciente neutropénico sin fluctuación**: ahí se empieza con **antibióticos EV solos**, y se hace examen bajo anestesia si no mejora.',
   'fuente': f'{S}, cap. 53, p. 1409 (pdf 1433); {A}, p. 153-154 (pdf 181-182)'},
  {'tipo': 'qa', 'items': [
    ['¿Tratamiento del absceso perianal?', '**Incisión y drenaje**. Antibiótico solo en pacientes de riesgo.'],
    ['¿Quién sí recibe antibiótico?', 'Inmunodeprimidos, diabéticos, **celulitis extensa**, prótesis o valvulopatías de alto riesgo, y pacientes con **VIH** (según el ABSITE).'],
    ['Leucemia, neutropenia grave, dolor anal con induración sin fluctuación: ¿qué haces?', '**Antibióticos EV de amplio espectro**; si no mejora o aparece fluctuación, **examen bajo anestesia** y drenaje; biopsia y cultivo de la induración.'],
    ['¿Qué complicación a largo plazo se vigila?', 'La **fístula anal** y la recidiva (cerca de 10%).']],
   'fuente': f'{S}, cap. 53, p. 1409 y 1417 (pdf 1433, 1441); {A}, p. 153-154 (pdf 181-182) y p. 406 (pdf 434)'},
 ]},

 # ------------------------------------------------------------------ 6a. CLABSI
 {'id': 'infeccion-cateter-venoso-central', 'titulo': 'Infección del catéter venoso central (CLABSI)', 'bloques': [
  {'tipo': 'p', 'texto': '**CLABSI** = infección de la **sangre** (hemocultivo positivo) en un paciente con **catéter venoso central**, **sin otra fuente** que explique el cuadro. Es la **causa más frecuente de bacteriemia nosocomial** y tiene una **mortalidad de 25%**. **Gérmenes:** **estafilococos** (***S. aureus*** y coagulasa-negativos), **enterococos**, **bacilos gramnegativos aerobios** y **hongos** (***Candida albicans***).',
   'fuente': f'{S}, cap. 11, p. 233 (pdf 257); cap. 12, p. 247 (pdf 271); cap. 22, p. 542 (pdf 566)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**Retirar el catéter** es parte central del tratamiento. En el paciente crítico **no se recomienda intentar salvar el catéter solo con antibióticos**.',
    'Iniciar **antibiótico empírico** apenas se sospeche; para **SARM** (MRSA) se recomienda **vancomicina**.',
    'Luego se **ajusta según el antibiograma** (desescalar).',
    '**No** se cultiva la **punta** del catéter retirado: suele ser engañoso.',
    'Retirar el catéter siempre si hay **inflamación local o sistémica** o si el paciente está **inmunocomprometido**.',
    'La antibioterapia por el mismo catéter y el **biofilm** explican las bacteriemias que **recurren**.'],
   'fuente': f'{S}, cap. 12, p. 247 (pdf 271); cap. 22, p. 542 (pdf 566)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'Depende del germen: de **7 días a 6 semanas**.',
    'Se continúa hasta que los cultivos sean negativos, o se reduce según el antibiograma.',
    'Las complicaciones a distancia (por ejemplo, **endocarditis**) alargan el tratamiento.'],
   'fuente': f'{S}, cap. 22, p. 542 (pdf 566); cap. 12, p. 247 (pdf 271)'},
  {'tipo': 'perla', 'texto': 'El mejor tratamiento es **prevenir**: lavado de manos, **barrera estéril total** al insertar, **clorhexidina alcohólica al 2%**, **evitar la vena femoral** y **retirar el catéter apenas no haga falta**. Con una lista de verificación las CLABSI bajaron **58%** en las UCI.',
   'fuente': f'{S}, cap. 11, p. 233 (pdf 257); cap. 22, p. 542 (pdf 566)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué germen se cubre con vancomicina en una infección de catéter?', '**SARM** (*S. aureus* resistente a meticilina).'],
    ['¿Qué haces con el catéter?', '**Retirarlo**; en el crítico no se intenta salvarlo solo con antibióticos.'],
    ['¿Se manda la punta del catéter a cultivo?', '**No**: los resultados suelen ser engañosos.'],
    ['¿Qué sitio de inserción se evita?', 'La **vena femoral**.']],
   'fuente': f'{S}, cap. 12, p. 247 (pdf 271); cap. 22, p. 542 (pdf 566)'},
 ]},

 # ------------------------------------------------------------------ 6b. CAUTI
 {'id': 'infeccion-urinaria-sonda', 'titulo': 'Infección urinaria asociada a sonda (CAUTI)', 'bloques': [
  {'tipo': 'p', 'texto': 'La **infección urinaria** es la **infección hospitalaria más frecuente** y cerca del **75%** se asocia a una **sonda urinaria**. **CAUTI** = infección urinaria (síntomas como dolor suprapúbico, urgencia, polaquiuria o fiebre) con **cultivo de orina con más de 10⁵ UFC** en un paciente con sonda por **más de 2 días**. **Cada día** con sonda aumenta el riesgo de **3 a 7%**. Si **no hay piuria ni crecimiento bacteriano**, el diagnóstico se pone en duda. Los libros revisados **no detallan los gérmenes**.',
   'fuente': f'{S}, cap. 11, p. 233 (pdf 257); cap. 22, p. 542 (pdf 566)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**Antibiótico empírico** al inicio, **cambiar la sonda** y medidas de apoyo.',
    'Luego se **reduce el espectro** según el cultivo y el antibiograma.',
    'Un paciente con sonda y **sepsis** (fiebre, taquicardia, hipotensión, lactato alto): se maneja como **sepsis** (antibiótico de amplio espectro en la primera hora).'],
   'fuente': f'{S}, cap. 22, p. 543 (pdf 567); {A}, p. 402 (pdf 430), pregunta 2'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'No hay una duración óptima bien establecida; se acepta **7 a 14 días**, según el germen.'],
   'fuente': f'{S}, cap. 22, p. 543 (pdf 567)'},
  {'tipo': 'perla', 'texto': 'La clave es **prevenir**: usar sonda **solo si hace falta**, ponerla con técnica **estéril** y **retirarla lo antes posible** (idealmente **antes de las 48 horas** después de la cirugía). Más de 2 días de sonda = más infecciones urinarias y más días de hospital.',
   'fuente': f'{S}, cap. 11, p. 233 (pdf 257); {A}, p. 397 (pdf 425) y p. 402 (pdf 430)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuándo se llama "asociada a sonda"?', 'Con sonda colocada **más de 2 días** y cultivo positivo con síntomas.'],
    ['¿Qué se hace además del antibiótico?', '**Cambiar** (o retirar) la **sonda**.'],
    ['¿Cuántos días de tratamiento?', '**7 a 14 días**, según el germen.'],
    ['¿Cuándo se debe retirar la sonda después de operar?', '**Antes del día 2** del posoperatorio, si es posible.']],
   'fuente': f'{S}, cap. 11, p. 233 (pdf 257); cap. 22, p. 542-543 (pdf 566-567); {A}, p. 397 (pdf 425)'},
 ]},

 # ------------------------------------------------------------------ 6c. NAR
 {'id': 'neumonia-asociada-respirador', 'titulo': 'Neumonía asociada al respirador (NAR)', 'bloques': [
  {'tipo': 'p', 'texto': 'Neumonía diagnosticada **después de 48 horas de intubación** (la nosocomial, 48 horas después de ingresar). La **intubación prolongada** aumenta el riesgo. Lo que más importa para el tratamiento es si hay **riesgo de gérmenes multirresistentes**: **antibióticos recibidos en los últimos 90 días**, **shock séptico**, **SDRA**, **5 o más días de hospitalización** o **terapia de reemplazo renal**.',
   'fuente': f'{S}, cap. 11, p. 233 (pdf 257); cap. 22, p. 531 (pdf 555)'},
  {'tipo': 'lista', 'titulo': '¿Qué antibiótico?', 'items': [
    '**Antes de empezar:** enviar **cultivo** (lavado broncoalveolar o aspirado endotraqueal).',
    '**SIN factores de riesgo** de multirresistencia: **cefepima sola**.',
    '**CON factores de riesgo**: **vancomicina + cefepima + levofloxacino**, hasta que el cultivo permita dirigir el tratamiento.',
    'Sabiston avisa que las prácticas locales, los formularios y la resistencia **varían por región**: conviene tener una pauta del hospital hecha con el farmacéutico de la UCI.'],
   'fuente': f'{S}, cap. 22, p. 531 (pdf 555)'},
  {'tipo': 'lista', 'titulo': '¿Cuánto tiempo?', 'items': [
    'Sabiston indica un total de **8 días**, ajustando el tratamiento cuando llegue el cultivo.'],
   'fuente': f'{S}, cap. 22, p. 531 (pdf 555)'},
  {'tipo': 'perla', 'texto': 'La prevención es lo principal: **cabecera de la cama a más de 30°**, **sacar al paciente del respirador lo antes posible** (suspender la sedación a diario, pruebas de respiración espontánea, movilización temprana), **aspiración subglótica**, **enjuague con clorhexidina** y espirometría incentivada.',
   'fuente': f'{S}, cap. 11, p. 233 (pdf 257); cap. 22, p. 531 (pdf 555)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué se hace antes de dar el antibiótico?', 'Tomar **cultivo** (lavado broncoalveolar o aspirado endotraqueal).'],
    ['NAR sin factores de riesgo de multirresistencia: ¿qué se da?', '**Cefepima**.'],
    ['¿Y con factores de riesgo?', '**Vancomicina + cefepima + levofloxacino**, hasta tener el cultivo.'],
    ['¿Una medida simple para prevenirla?', '**Elevar la cabecera más de 30°** y **retirar el respirador cuanto antes**.']],
   'fuente': f'{S}, cap. 22, p. 531 (pdf 555); cap. 11, p. 233 (pdf 257)'},
 ]},
]
