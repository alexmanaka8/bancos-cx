# Familias de antibióticos: grupo OTROS ANTIBIÓTICOS (no betalactámicos).
# Cada bloque lleva su fuente (página impresa y, entre paréntesis, página del pdf).
S = 'Sabiston 21.ª ed.'
A = 'de Virgilio, ABSITE 3.ª ed.'

# StatPearls (NCBI Bookshelf). Se indica qué parte se leyó de cada uno.
SP_VAN = 'StatPearls: Vancomycin, NCBI Bookshelf NBK459263 (actualizado 2024; resumen y fragmentos); Children’s of Alabama, «Antimicrobial Overview» (tabla de espectro, 2018)'
SP_VANRX = 'StatPearls: Vancomycin Infusion Reaction, NCBI Bookshelf NBK482506 (actualizado 2025; resumen)'
SP_LZD = 'StatPearls: Linezolid, NCBI Bookshelf NBK539793 (actualizado 2024; resumen y fragmentos); Children’s of Alabama, «Antimicrobial Overview» (tabla de espectro, 2018)'
SP_DAP = 'StatPearls: Daptomycin, NCBI Bookshelf NBK470407 (actualizado 2024; resumen y fragmentos); Children’s of Alabama, «Antimicrobial Overview» (tabla de espectro, 2018)'
SP_AMG = 'StatPearls: Aminoglycosides, NCBI Bookshelf NBK541105 (actualizado 2023)'
SP_CIP = 'StatPearls: Ciprofloxacin, NCBI Bookshelf NBK535454 (actualizado 2023)'
SP_MOX = 'StatPearls: Moxifloxacin, NCBI Bookshelf NBK599511 (actualizado 2024)'
SP_LEV = 'StatPearls: Levofloxacin, NCBI Bookshelf NBK545180 (actualizado 2024; resumen)'
SP_MTZ = 'StatPearls: Metronidazole, NCBI Bookshelf NBK539728 (actualizado 2023; resumen y fragmentos); Children’s of Alabama, «Antimicrobial Overview» (tabla de espectro, 2018)'
SP_CLI = 'StatPearls: Clindamycin, NCBI Bookshelf NBK519574 (actualizado 2024)'
SP_AZI = 'StatPearls: Azithromycin, NCBI Bookshelf NBK557766'
SP_DOX = 'StatPearls: Doxycycline Hyclate, NCBI Bookshelf NBK555888 (actualizado 2025; resumen)'
SP_TMP = 'StatPearls: Trimethoprim-Sulfamethoxazole, NCBI Bookshelf NBK513232 (actualizado 2026; resumen)'
SP_FLU = 'StatPearls: Fluconazole, NCBI Bookshelf NBK537158 (actualizado 2024; resumen)'
SP_CAS = 'StatPearls: Caspofungin, NCBI Bookshelf NBK545140 (actualizado 2024; resumen)'

# Dato repetido de ABSITE: antibióticos según dónde actúan
A_MEC = f'{A}, p. 398 (pdf 426)'
# Sabiston: resistencias (MRSA, ERV, hongos)
S_ERV = f'{S}, cap. 11, p. 234-235 (pdf 258-259)'
S_MRSA = f'{S}, cap. 12, p. 244 (pdf 268)'
S_CDIFF = f'{S}, cap. 12, p. 269 (pdf 293); tabla 11.5, p. 232 (pdf 256)'

TEMAS = [
 # ------------------------------------------------------------------ 1
 {'id': 'vancomicina', 'titulo': 'Glucopéptidos: vancomicina (IV y oral)', 'bloques': [
  {'tipo': 'p', 'texto': 'La **vancomicina** es un antibiótico **glucopéptido**. Actúa sobre la **pared de la bacteria** (bloquea su síntesis). Hay **dos usos muy distintos**: la **vancomicina IV** trata infecciones **de todo el cuerpo** (sobre todo por *Staphylococcus aureus* resistente a meticilina, **SARM**) y la **vancomicina oral** se queda **en el intestino** y trata la colitis por *C. difficile*.',
   'fuente': f'{A_MEC}; {SP_VAN}; {S_CDIFF}'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '**SARM** (*S. aureus* resistente a meticilina). Sabiston recomienda vancomicina para el tratamiento **empírico** del SARM, por ejemplo en la bacteriemia por catéter.',
    '**Grampositivos** en general: en la profilaxis quirúrgica se usa **vancomicina** (o clindamicina) en el **alérgico a los β-lactámicos** (ver Profilaxis).',
    '***C. difficile*** (solo la **vancomicina oral**): es de **primera elección**, junto con la fidaxomicina, para el primer episodio.'],
   'fuente': f'{S}, cap. 12, p. 247 (pdf 271); {S}, cap. 12, p. 269 (pdf 293); {S}, cap. 10, p. 209 (pdf 233)'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    '***Enterococcus* resistente a vancomicina (ERV)**, por definición. Casi todos son *E. faecium*. Las opciones son pocas: daptomicina o linezolid (ver Linezolid y daptomicina).',
    'Como cubre estafilococos y estreptococos, si en la operación también son probables **gramnegativos** se le **añade otro fármaco** (en el alérgico: aztreonam, gentamicina o una dosis de fluoroquinolona).'],
   'fuente': f'{S_ERV}; {S}, cap. 10, p. 210 (pdf 234), nota d de la tabla 10.13'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Infección de herida / sitio quirúrgico con riesgo de SARM**: Sabiston da como opciones vancomicina, daptomicina, linezolid o ceftarolina.',
    '**Profilaxis** en el alérgico a β-lactámicos o con SARM (ver Profilaxis).',
    '***C. difficile*, episodio inicial:** **vancomicina oral** 10 días (o fidaxomicina). Si el episodio es **fulminante** (hipotensión, shock, íleo, megacolon): vancomicina oral en dosis más alta; con **íleo** se agrega vancomicina por **recto** y **metronidazol IV**. En el megacolon se piensa en **colectomía** (ver Tratamiento).',
    'Dosis habitual adulto, C. difficile inicial (dato de apoyo): 125 mg por boca 4 veces al día por 10 días.'],
   'fuente': f'{S_MRSA}; {S_CDIFF}; {S}, cap. 52, p. 1357 (pdf 1381); {A}, p. 125 y 443 (pdf 153 y 471)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    '**Nefrotoxicidad** (daño del riñón), sobre todo con la vía IV. Se elimina por el riñón.',
    '**Reacción a la infusión** (antes "síndrome del hombre rojo"): enrojecimiento y picazón de cara, cuello y tórax por **liberación de histamina**. Depende de la **dosis** y de **qué tan rápido** se pasa. Se **detiene** la infusión y se reinicia **más lento**. No es una alergia verdadera (la anafilaxia es otra cosa).',
    'También pueden dar **hipotensión** e hipersensibilidad.',
    'La vancomicina **oral casi no se absorbe** (biodisponibilidad menor de 10 %): por eso actúa en el colon.'],
   'fuente': f'{SP_VAN}; {SP_VANRX}; {A}, p. 435 (pdf 463)'},
  {'tipo': 'perla', 'texto': 'Para *C. difficile* la vancomicina va **por la boca** (o por el recto si hay íleo), **no** por la vena: el fármaco tiene que **llegar al colon**. La IV sirve para infecciones del resto del cuerpo (SARM). Y la vancomicina **no cubre ERV**: ahí se piensa en daptomicina o linezolid.',
   'fuente': f'{S_CDIFF}; {SP_VAN}; {S_ERV}'},
  {'tipo': 'qa', 'items': [
    ['¿Cuál es el antibiótico de primera elección para *C. difficile* y por qué vía?', '**Vancomicina oral** (o fidaxomicina), 10 días. El metronidazol solo es alternativa si no hay ninguno de los dos y la enfermedad es leve.'],
    ['Paciente con *C. difficile* fulminante e íleo: ¿qué se usa?', '**Vancomicina oral en dosis alta + vancomicina rectal + metronidazol IV**, y se valora la **colectomía**.'],
    ['Pasas la vancomicina muy rápido y el paciente se pone rojo y con picazón: ¿qué es y qué haces?', 'Reacción a la infusión por **liberación de histamina**. Se **para** la infusión y se reinicia **más lenta**.'],
    ['¿Qué mecanismo tiene la vancomicina?', 'Inhibe la **síntesis de la pared celular**.'],
    ['¿La vancomicina cubre ERV?', '**No.** Para ERV se usa **daptomicina** o **linezolid**.']],
   'fuente': f'{S_CDIFF}; {SP_VANRX}; {A_MEC}; {S_ERV}'},
 ]},

 # ------------------------------------------------------------------ 2
 {'id': 'linezolid-daptomicina', 'titulo': 'Linezolid y daptomicina (MRSA y ERV)', 'bloques': [
  {'tipo': 'p', 'texto': 'Son dos alternativas **solo para grampositivos resistentes**. El **linezolid** (oxazolidinona) bloquea la **síntesis de proteínas** (subunidad 50S) y es **bacteriostático**. La **daptomicina** (lipopéptido cíclico) es **bactericida** y se da por **vena**.',
   'fuente': f'{S}, cap. 11, p. 235 (pdf 259); {A}, p. 398 y 405 (pdf 426 y 433); {SP_LZD}; {SP_DAP}'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '**ERV** (enterococo resistente a vancomicina): hoy el tratamiento de la infección invasiva por ERV es sobre todo **daptomicina o linezolid**. La daptomicina es bactericida contra muchas cepas; el linezolid es bacteriostático.',
    '**SARM**: ambos están en la lista de Sabiston para infección de herida con riesgo de SARM (junto con vancomicina y ceftarolina).',
    'El linezolid tiene **biodisponibilidad oral excelente** (la pastilla equivale a la vena).'],
   'fuente': f'{S_ERV}; {S_MRSA}'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    'Los dos son para **grampositivos**. El linezolid **no está aprobado** para infecciones por gramnegativos; la daptomicina solo actúa contra grampositivos.',
    'La **daptomicina NO sirve en pulmón**: la **inactiva el surfactante pulmonar**. No se usa para neumonía ni absceso pulmonar.'],
   'fuente': f'{SP_LZD}; {SP_DAP}; {A}, p. 404 (pdf 432)'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Infección invasiva por ERV** (bacteriemia, infección de cavidad): paciente de riesgo = inmunodeprimido, crítico, con sonda o catéter central, o en el **posoperatorio de cirugía abdominal o torácica mayor**.',
    '**Infección de herida por SARM** cuando se necesita una alternativa a la vancomicina.',
    'Ojo: muchos aislados de ERV son solo **colonización** (no se tratan); se trata el ERV asociado a **bacteriemia** o infección sintomática.'],
   'fuente': f'{S_ERV}; {S_MRSA}'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    '**Linezolid:** toxicidad potencial importante e **interacciones con otros medicamentos**. En ABSITE el linezolid está en la lista de fármacos **serotoninérgicos** (riesgo de **síndrome serotoninérgico** si se junta con ISRS y otros). StatPearls añade **mielosupresión** (baja de plaquetas y otras células), hipoglucemia, acidosis láctica y **neuropatía** si el curso dura 28 días o más.',
    '**Daptomicina:** toxicidad relativamente **mínima**. StatPearls menciona **miopatía / rabdomiólisis** (vigilar CPK), neumonía eosinofílica y anafilaxia. Es frecuente que aparezcan cepas de ERV **no sensibles**.',
    'La resistencia al linezolid es **muy rara** y puede aparecer con exposición prolongada.'],
   'fuente': f'{S}, cap. 11, p. 235 (pdf 259); {A}, p. 428 (pdf 456); {SP_LZD}; {SP_DAP}'},
  {'tipo': 'perla', 'texto': 'ERV: **daptomicina** (bactericida, poca toxicidad) o **linezolid** (bacteriostático, más interacciones, buena vía oral). Y recuerda: la **daptomicina no se usa en el pulmón**.',
   'fuente': f'{S}, cap. 11, p. 235 (pdf 259); {A}, p. 404 (pdf 432)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué antibióticos se usan para una infección invasiva por ERV?', '**Daptomicina** o **linezolid**.'],
    ['¿Por qué la daptomicina no sirve para neumonía?', 'Porque el **surfactante pulmonar la inactiva**.'],
    ['¿Qué ventaja tiene el linezolid en cuanto a la vía?', 'Su **biodisponibilidad oral es excelente**: la vía oral equivale a la IV.'],
    ['Paciente con linezolid que además toma un ISRS y se pone agitado, con fiebre y temblor: ¿qué piensas?', '**Síndrome serotoninérgico**: se suspenden los fármacos serotoninérgicos.'],
    ['¿Linezolid es bactericida o bacteriostático?', '**Bacteriostático.** La daptomicina es la bactericida.']],
   'fuente': f'{S}, cap. 11, p. 235 (pdf 259); {A}, p. 404 y 428 (pdf 432 y 456)'},
 ]},

 # ------------------------------------------------------------------ 3
 {'id': 'aminoglucosidos', 'titulo': 'Aminoglucósidos (gentamicina, amikacina)', 'bloques': [
  {'tipo': 'p', 'texto': 'Los aminoglucósidos (**gentamicina, amikacina, tobramicina**) son **bactericidas**. Se unen a la subunidad **30S** del ribosoma y la bacteria **lee mal** el código y no puede fabricar proteínas. Casi siempre se dan por **vía parenteral** (IV o IM).',
   'fuente': f'{SP_AMG}; {A}, p. 398 (pdf 426)'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '**Bacterias aerobias**, sobre todo **gramnegativas** (y micobacterias).',
    'Sirven en bacterias **multirresistentes**: por eso se usan en **sepsis grave** y en **infección intraabdominal complicada** de forma empírica.',
    'Para las **enterobacterias resistentes a carbapenémicos (ERC)**, Sabiston los incluye entre las opciones, en **combinación** con otros antibióticos.'],
   'fuente': f'{SP_AMG}; {S}, cap. 11, p. 234 (pdf 258)'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    'Cubren **aerobios** (StatPearls). En las pautas de profilaxis de Sabiston **se combinan con metronidazol o clindamicina** cuando se quiere cubrir anaerobios (ver Profilaxis).',
    'En la profilaxis para el alérgico a β-lactámicos van **junto con clindamicina o vancomicina**, que cubren grampositivos (ver Profilaxis).'],
   'fuente': f'{SP_AMG}; {S}, cap. 10, p. 209-210 (pdf 233-234)'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Fractura abierta grado II y III:** la práctica estándar es agregar un aminoglucósido a la cefazolina para cubrir **gramnegativos**. Sabiston recuerda que se buscan alternativas por la **nefrotoxicidad**.',
    '**Profilaxis** en el alérgico a β-lactámicos (con clindamicina o metronidazol). La gentamicina de profilaxis se limita a **una sola dosis** antes de operar (ver Profilaxis).',
    '**Infección intraabdominal complicada o sepsis grave:** empírico, **no más de 2 días** por la toxicidad.'],
   'fuente': f'{S}, cap. 19, p. 458 (pdf 482); {S}, cap. 10, p. 212 (pdf 236), nota g; {SP_AMG}'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    '**Nefrotoxicidad:** hasta **10-25 %** de los pacientes. Por daño del túbulo renal y menos flujo al riñón. Suele ser **reversible**. Riesgo mayor con **deshidratación**, enfermedad del hígado, y con **AINE, ciclosporina y diuréticos**.',
    '**Ototoxicidad:** reportada en **2-45 %** de adultos, depende de la dosis. Gentamicina, estreptomicina y tobramicina dañan más el **equilibrio (vestibular)**; **amikacina** daña más la **audición (coclear)**. La pérdida vestibular puede recuperarse; la **sordera es irreversible**.',
    '**Bloqueo neuromuscular:** menos frecuente. Evitar en **miastenia gravis**; cuidado con bloqueadores de calcio.',
    'No hay antídoto. Se vigila la **creatinina** y a veces la audiometría, con **niveles del fármaco**.'],
   'fuente': f'{SP_AMG}'},
  {'tipo': 'perla', 'texto': 'Los aminoglucósidos dan **nefrotoxicidad** (reversible) y **ototoxicidad** (la sordera no se recupera). Por eso se usan **pocos días** y con vigilancia de creatinina; en profilaxis, **una sola dosis**.',
   'fuente': f'{SP_AMG}; {S}, cap. 10, p. 212 (pdf 236)'},
  {'tipo': 'qa', 'items': [
    ['¿Cuáles son los efectos adversos clásicos de los aminoglucósidos?', '**Nefrotoxicidad, ototoxicidad** y **bloqueo neuromuscular**.'],
    ['¿Cuál de los dos daños es reversible: el del riñón o el del oído?', 'El **renal** suele ser reversible; la **pérdida de audición** es **irreversible** (la vestibular se puede recuperar).'],
    ['¿Qué aminoglucósido daña más la audición y cuál más el equilibrio?', '**Amikacina:** más **coclear** (audición). **Gentamicina:** más **vestibular** (equilibrio).'],
    ['¿Qué factores aumentan la nefrotoxicidad?', '**Deshidratación**, enfermedad hepática y uso de **AINE, ciclosporina o diuréticos**.'],
    ['Fractura abierta grado III: ¿por qué se agrega un aminoglucósido?', 'Para cubrir **gramnegativos**; se añade a la cefazolina.']],
   'fuente': f'{SP_AMG}; {S}, cap. 19, p. 458 (pdf 482)'},
 ]},

 # ------------------------------------------------------------------ 4
 {'id': 'fluoroquinolonas', 'titulo': 'Fluoroquinolonas (ciprofloxacino, levofloxacino, moxifloxacino)', 'bloques': [
  {'tipo': 'p', 'texto': 'Las **fluoroquinolonas** son **bactericidas** y bloquean la **ADN girasa** y la topoisomerasa IV (impiden copiar el ADN de la bacteria). Se dan **por boca o por vena**. El **ciprofloxacino** es la más potente contra **gramnegativos** y la más activa contra *Pseudomonas*; **levofloxacino y moxifloxacino** son las "respiratorias".',
   'fuente': f'{SP_CIP}; {SP_MOX}; {A_MEC}'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '**Ciprofloxacino:** bacilos **gramnegativos** (enterobacterias como *E. coli*, *Salmonella*, *Shigella*) y *Pseudomonas aeruginosa*; algunos grampositivos.',
    '**Levofloxacino y moxifloxacino:** además cubren *S. pneumoniae* y gérmenes **atípicos** (*Mycoplasma*, *Chlamydia*, *Legionella*).',
    '**Moxifloxacino** está aprobado para **infección intraabdominal complicada** y de piel y partes blandas.'],
   'fuente': f'{SP_CIP}; {SP_MOX}'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    'El **ciprofloxacino** no es primera línea para neumonía por neumococo sensible a penicilina.',
    '*Neisseria gonorrhoeae* tiene **resistencia alta** al ciprofloxacino, y la resistencia de *E. coli* en infecciones urinarias **va en aumento**.',
    'Por la resistencia, el uso empírico se evalúa **caso por caso**.'],
   'fuente': f'{SP_CIP}'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Profilaxis** en el alérgico a β-lactámicos: **una dosis** de fluoroquinolona suele ser segura (ver Profilaxis).',
    '**Infección intraabdominal complicada:** el moxifloxacino está aprobado para ella. En profilaxis de cirugía biliar o colorrectal en el alérgico, la pauta es **metronidazol + aminoglucósido o fluoroquinolona** (ver Tratamiento y Profilaxis).',
    '***H. pylori*:** el **levofloxacino** forma parte de una de las triples terapias (con IBP y amoxicilina).',
    '**Mordeduras y heridas marinas:** ciprofloxacino (o TMP-SMX o doxiciclina) en el paciente ambulatorio; en el alérgico a penicilina, clindamicina con una fluoroquinolona.'],
   'fuente': f'{SP_MOX}; {S}, cap. 10, p. 209 y 212 (pdf 233 y 236), nota f; {S}, cap. 49, p. 1210 (pdf 1234); {S}, p. 512 y 517 (pdf 536 y 541)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    '**Tendinitis y rotura de tendón** (sobre todo **Aquiles**): advertencia de caja negra. Riesgo mayor con **corticoides** y en **ancianos**.',
    '**Neuropatía periférica** y efectos **neuropsiquiátricos** (agitación, alucinaciones, convulsiones).',
    '**Empeoran la miastenia gravis.**',
    '**Prolongan el QT** (arritmias), alteran la **glucosa** (alta o baja).',
    '**Aneurisma y disección de aorta** (más con tratamiento largo y edad avanzada).',
    'Facilitan la **colitis por *C. difficile***. Las sales de **aluminio, magnesio, calcio** bajan su absorción.'],
   'fuente': f'{SP_CIP}; {SP_MOX}; {S}, p. 531 (pdf 555)'},
  {'tipo': 'perla', 'texto': 'Fluoroquinolona = piensa en **tendón de Aquiles**, **QT**, **aorta** y **miastenia**. En profilaxis, **una sola dosis** es segura; el riesgo viene con los **cursos largos**.',
   'fuente': f'{SP_CIP}; {S}, cap. 10, p. 212 (pdf 236), nota f'},
  {'tipo': 'qa', 'items': [
    ['¿Cuál es el efecto adverso "de caja negra" más conocido de las fluoroquinolonas?', '**Tendinitis y rotura de tendón**, sobre todo el **Aquiles**.'],
    ['¿Quién tiene más riesgo de rotura tendinosa?', 'El **anciano** y quien usa **corticoides**.'],
    ['¿Qué fluoroquinolona es la más activa contra *Pseudomonas*?', 'El **ciprofloxacino**.'],
    ['Paciente con miastenia gravis: ¿fluoroquinolona?', '**Evitar**: puede empeorar la debilidad muscular.'],
    ['¿Qué mecanismo de acción tienen?', 'Inhiben la **ADN girasa** (y topoisomerasa IV): bloquean la replicación del ADN.']],
   'fuente': f'{SP_CIP}; {SP_MOX}; {A_MEC}'},
 ]},

 # ------------------------------------------------------------------ 5
 {'id': 'metronidazol', 'titulo': 'Metronidazol', 'bloques': [
  {'tipo': 'p', 'texto': 'El **metronidazol** actúa **solo contra anaerobios** (y protozoos): necesita ser **reducido** para activarse, y eso solo pasa en **células anaerobias**. Daña el **ADN** del germen. Se da por boca o por vena.',
   'fuente': f'{A}, p. 404-405 (pdf 432-433); {SP_MTZ}'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '**Anaerobios**, como *Bacteroides fragilis* (colon).',
    '**Protozoos:** *Entamoeba histolytica* (amebiasis), *Giardia*, *Trichomonas*.',
    '***C. difficile*:** es alternativa en enfermedad **leve** si no hay vancomicina ni fidaxomicina.'],
   'fuente': f'{A}, p. 404-405 (pdf 432-433); {SP_MTZ}; {S}, cap. 54, p. 1459 (pdf 1483); {S_CDIFF}'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    '**Bacterias aerobias**: no actúa en ellas. Por eso se **combina** con una cefalosporina, ciprofloxacino o un aminoglucósido, que cubren los aerobios (ver Tratamiento).',
    'Como **solo** fármaco en *C. difficile* ya **no es de primera línea**.'],
   'fuente': f'{A}, p. 404-405 (pdf 432-433); {SP_MTZ}; {S}, cap. 10, p. 209 (pdf 233)'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Infección intraabdominal comunitaria:** ceftriaxona (o cefotaxima) **+ metronidazol**. La cefalosporina no cubre anaerobios (ver Tratamiento).',
    '**Profilaxis colorrectal y de apendicectomía:** cefazolina **+ metronidazol** (ver Profilaxis).',
    '**Absceso hepático amebiano:** **metronidazol** por boca. La aspiración se piensa si el diagnóstico es dudoso, si no mejora en **3-5 días** o si hay riesgo de rotura (absceso mayor de 5 cm o lóbulo izquierdo).',
    '***C. difficile* fulminante con íleo:** se agrega **metronidazol IV** a la vancomicina oral y rectal.',
    '***H. pylori*:** parte de la terapia cuádruple con bismuto, y sustituye a la amoxicilina si hay **alergia a penicilina**.'],
   'fuente': f'{S}, cap. 54, p. 1458-1459 (pdf 1482-1483); {A}, p. 41 (pdf 69); {S_CDIFF}; {S}, cap. 49, p. 1210 (pdf 1234)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    '**Efecto antabús** (reacción tipo disulfiram): con **alcohol** da náuseas y vómitos intensos.',
    'Náuseas, vómitos, diarrea y **sabor metálico**; también confusión y **neuropatía periférica** (StatPearls).',
    'Aumenta el efecto de la **warfarina** (inhibe su metabolismo): vigilar INR.'],
   'fuente': f'{A}, p. 435 (pdf 463); {A}, p. 427 (pdf 455); {SP_MTZ}'},
  {'tipo': 'perla', 'texto': 'Metronidazol = **solo anaerobios** (y amebas). Nunca va solo en una infección mixta: se junta con algo que cubra **aerobios**. Y **alcohol + metronidazol = vómitos** (efecto antabús).',
   'fuente': f'{A}, p. 404-405 y 435 (pdf 432-433 y 463)'},
  {'tipo': 'qa', 'items': [
    ['¿Por qué el metronidazol solo actúa en anaerobios?', 'Porque necesita **reducirse** para activarse y eso solo ocurre en **células anaerobias**.'],
    ['¿Qué pasa si el paciente toma alcohol con metronidazol?', '**Reacción tipo disulfiram (antabús):** náuseas y vómitos intensos.'],
    ['¿Por qué la ceftriaxona va con metronidazol en la peritonitis?', 'La ceftriaxona **no cubre anaerobios**; el metronidazol sí.'],
    ['Absceso hepático amebiano: ¿tratamiento?', '**Metronidazol** por boca; el drenaje o aspiración casi nunca hace falta.'],
    ['¿Cuándo se usa metronidazol IV en *C. difficile*?', 'En la forma **fulminante con íleo**, junto con vancomicina oral y rectal.']],
   'fuente': f'{A}, p. 404-405 y 435 (pdf 432-433 y 463); {S}, cap. 54, p. 1459 (pdf 1483); {S_CDIFF}'},
 ]},

 # ------------------------------------------------------------------ 6
 {'id': 'clindamicina', 'titulo': 'Clindamicina', 'bloques': [
  {'tipo': 'p', 'texto': 'La **clindamicina** (lincosamida) bloquea la **síntesis de proteínas** (subunidad 50S). Puede ser bacteriostática o bactericida según el germen. Cubre **grampositivos** y **anaerobios**.',
   'fuente': f'{SP_CLI}; {A}, p. 405 (pdf 433)'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '**Grampositivos:** *S. aureus* sensible a meticilina, *S. pyogenes*, neumococo sensible a penicilina. Se usa en partes blandas por su eficacia frente a **SARM** (como tratamiento ambulatorio).',
    '**Anaerobios:** *Clostridium perfringens*, *Fusobacterium*, *Peptostreptococcus*, *Prevotella*.',
    '**Neutraliza toxinas** en infecciones por estreptococo y *Clostridium* (ver abajo).'],
   'fuente': f'{SP_CLI}; {S}, cap. 11, p. 227 (pdf 251)'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    'No es para **gramnegativos**: Sabiston dice que cuando son probables otros gérmenes distintos de estafilococos y estreptococos se **combina** la clindamicina con otro fármaco (aztreonam, gentamicina o fluoroquinolona en el alérgico).',
    'Algunos estreptococos y estafilococos **resistentes a macrólidos** también pueden serlo a clindamicina (resistencia cruzada): por eso existe la prueba **D-test**.'],
   'fuente': f'{S}, cap. 10, p. 210 (pdf 234), nota d; {SP_CLI}'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Profilaxis** en el **alérgico a β-lactámicos** (sola o con aminoglucósido, aztreonam o fluoroquinolona; ver Profilaxis).',
    '**Fascitis necrosante / infección necrosante de tejidos blandos:** Sabiston la **añade siempre** al esquema inicial por su efecto **neutralizante de toxinas** (estreptococo y *Clostridium*).',
    '**Infección clostridial de herida (gangrena gaseosa):** ABSITE dice que limita la producción de toxina; el tratamiento sigue siendo **desbridamiento urgente** + antibiótico de amplio espectro.',
    '**Mordedura en alérgico a penicilina:** clindamicina + fluoroquinolona o TMP-SMX.'],
   'fuente': f'{S}, cap. 11, p. 227 (pdf 251); {A}, p. 447 (pdf 475); {S}, p. 512 (pdf 536)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    '***C. difficile*:** advertencia de caja negra. Va desde diarrea leve hasta **colitis grave** (puede requerir colectomía). Si aparece, se **suspende** la clindamicina.',
    'Náuseas, vómitos, diarrea; con vena, flebitis y sabor metálico.',
    'Tiene **efecto bloqueador neuromuscular**: cuidado con los relajantes musculares de la anestesia.',
    'Sabiston la cita junto con penicilinas, cefalosporinas de amplio espectro y fluoroquinolonas como antibióticos que **precipitan** la ICD.'],
   'fuente': f'{SP_CLI}; {S}, cap. 12, p. 269 (pdf 293)'},
  {'tipo': 'perla', 'texto': 'En la **fascitis necrosante** se agrega **clindamicina** porque **frena la producción de toxinas**; el pilar sigue siendo el **desbridamiento quirúrgico urgente**. Pero la clindamicina es de los antibióticos que más se asocian a **colitis por *C. difficile***.',
   'fuente': f'{S}, cap. 11, p. 227 (pdf 251); {A}, p. 447 (pdf 475); {SP_CLI}'},
  {'tipo': 'qa', 'items': [
    ['¿Por qué se agrega clindamicina en la fascitis necrosante?', 'Por su efecto **neutralizante de toxinas** (estreptococo y *Clostridium*).'],
    ['¿Qué efecto adverso grave lleva advertencia de caja negra?', '**Colitis por *C. difficile*.**'],
    ['¿Qué anaerobios cubre?', '*C. perfringens*, *Fusobacterium*, *Peptostreptococcus*, *Prevotella*.'],
    ['¿Cuándo es la alternativa en profilaxis?', 'En el **alérgico a β-lactámicos** (junto con otro fármaco si hay riesgo de gramnegativos).'],
    ['Paciente con clindamicina que empieza con diarrea acuosa: ¿qué haces?', 'Sospechar ***C. difficile***, pedir **toxina en heces**, **suspender** el antibiótico si se puede y tratar con vancomicina oral.']],
   'fuente': f'{SP_CLI}; {S}, cap. 12, p. 269 (pdf 293)'},
 ]},

 # ------------------------------------------------------------------ 7
 {'id': 'macrolidos-tetraciclinas', 'titulo': 'Macrólidos (claritromicina, azitromicina) y tetraciclinas', 'bloques': [
  {'tipo': 'p', 'texto': 'Los **macrólidos** (azitromicina, claritromicina) bloquean la subunidad **50S** del ribosoma y son sobre todo **bacteriostáticos**. Las **tetraciclinas** (doxiciclina, tigeciclina) bloquean la subunidad **30S**. En cirugía se usan poco; los ves sobre todo en ***H. pylori***, infecciones de transmisión sexual y bacterias resistentes.',
   'fuente': f'{A_MEC}; {SP_AZI}; {SP_DOX}'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '**Azitromicina:** bacterias **atípicas** (*Chlamydia*, *Legionella*, *Mycoplasma*), neumococo y otros grampositivos; mayor actividad que la eritromicina contra gramnegativos.',
    '**Doxiciclina:** antibiótico de amplio espectro (clamidia, sífilis, gonorrea, Lyme, etc.).',
    '**Tigeciclina:** opción en infecciones por **enterobacterias resistentes a carbapenémicos (ERC)**, en **combinación** (por ejemplo carbapenémico + tigeciclina o colistina).'],
   'fuente': f'{SP_AZI}; {SP_DOX}; {S}, cap. 11, p. 234 (pdf 258)'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    'En ERC **no sirven solos**: las opciones en monoterapia son muy limitadas, por eso se **combinan** dos o más fármacos.',
    '*H. pylori* con **resistencia a macrólidos** (uso previo de claritromicina o resistencia local mayor de 15 %): no se usa la triple con claritromicina.'],
   'fuente': f'{S}, cap. 11, p. 234 (pdf 258); {S}, cap. 49, p. 1210 (pdf 1234)'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '***H. pylori* (úlcera duodenal):** **triple terapia** = IBP + **claritromicina** + amoxicilina, 14 días, si **no** hay resistencia a macrólidos ni alergia a penicilina. Si hay resistencia: **cuádruple con bismuto** (bismuto, **tetraciclina**, metronidazol, IBP), 10-14 días.',
    '**Proctitis por clamidia / ITS anorrectal:** azitromicina 1 g dosis única **o** doxiciclina 100 mg dos veces al día por 7 días (si también hay gonorrea, se agrega ceftriaxona). Dato de apoyo.',
    '**Heridas marinas y mordeduras:** doxiciclina es una opción ambulatoria.',
    '**ERC:** tigeciclina en combinación con un carbapenémico.'],
   'fuente': f'{S}, cap. 49, p. 1210 (pdf 1234); {S}, p. 1413 y 1415 (pdf 1437 y 1439); {S}, p. 517 (pdf 541); {S}, cap. 11, p. 234 (pdf 258)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    '**Macrólidos:** **prolongan el QT** (riesgo de torsades de pointes), náuseas y diarrea, rara vez daño hepático. La azitromicina da menos problemas cardiacos que eritromicina o claritromicina. Sabiston pide **cautela** con fluoroquinolonas y macrólidos en neumonía por sus riesgos.',
    '**Tetraciclinas:** en el embarazo se supone riesgo de **tinción de los dientes** y menor crecimiento óseo del feto.',
    '***H. pylori* (terapias):** efectos leves: diarrea, náuseas, vómitos, erupción y alteración del gusto.'],
   'fuente': f'{SP_AZI}; {S}, p. 2029 (pdf 2053); {S}, cap. 49, p. 1210 (pdf 1234); {S}, p. 531 (pdf 555)'},
  {'tipo': 'perla', 'texto': 'Para *H. pylori*: **triple** (IBP + claritromicina + amoxicilina) si **no** hay resistencia a macrólidos; **cuádruple con bismuto** (bismuto + tetraciclina + metronidazol + IBP) si hay riesgo de resistencia. Y recuerda: el riesgo es la **claritromicina previa** o resistencia local **mayor de 15 %**.',
   'fuente': f'{S}, cap. 49, p. 1210 (pdf 1234)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué lleva la triple terapia clásica para *H. pylori*?', '**IBP + claritromicina + amoxicilina** (14 días).'],
    ['¿Cuándo no se usa la claritromicina en *H. pylori*?', 'Si hubo **exposición previa a macrólidos** o la resistencia local es **mayor de 15 %**: se usa la **cuádruple con bismuto**.'],
    ['¿Qué lleva la terapia cuádruple con bismuto?', '**Bismuto, tetraciclina, metronidazol y un IBP.**'],
    ['Alergia a la penicilina en la triple: ¿qué se cambia?', 'La **amoxicilina** se sustituye por **metronidazol**.'],
    ['¿Qué arritmia pueden causar los macrólidos?', '**Prolongación del QT** con riesgo de *torsades de pointes*.']],
   'fuente': f'{S}, cap. 49, p. 1210 (pdf 1234); {SP_AZI}'},
 ]},

 # ------------------------------------------------------------------ 8
 {'id': 'tmp-smx', 'titulo': 'Trimetoprim-sulfametoxazol (TMP-SMX)', 'bloques': [
  {'tipo': 'p', 'texto': 'El **TMP-SMX** (cotrimoxazol) combina dos fármacos que bloquean **dos pasos seguidos** de la síntesis de **folato** de la bacteria. Por eso juntos son **bactericidas** (sinergia). El trimetoprim inhibe la **dihidrofolato reductasa**.',
   'fuente': f'{A_MEC}; {SP_TMP}; {S}, p. 2030 (pdf 2054)'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    'Se usa en **infección urinaria**, diarrea del viajero, shigelosis y para *Pneumocystis jirovecii* (tratamiento y prevención).',
    '**SARM** (uso fuera de ficha, en infecciones de partes blandas).'],
   'fuente': f'{SP_TMP}'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía', 'items': [
    '**Mordeduras** en alérgico a penicilina: clindamicina + TMP-SMX (o fluoroquinolona), y/o doxiciclina.',
    '**Heridas marinas** (ambulatorio): ciprofloxacino, TMP-SMX o doxiciclina.',
    '**Trasplante:** profilaxis de *Pneumocystis jirovecii* con TMP-SMX (o pentamidina).',
    '**Instrumentación de vías urinarias bajas** con factores de riesgo: aparece en las pautas de profilaxis (ver Profilaxis).'],
   'fuente': f'{S}, p. 511-512 (pdf 535-536); {S}, p. 517 (pdf 541); {S}, p. 636 (pdf 660); {S}, cap. 10, p. 210 (pdf 234)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos importantes', 'items': [
    '**Trombocitopenia** inducida por fármacos (la combinación trimetoprim-sulfonamida es una causa citada, aunque rara).',
    '**Interacción con la warfarina:** inhibe su metabolismo y puede subir el INR con riesgo de **sangrado**.',
    '**Embarazo:** mayor riesgo de **malformaciones congénitas** (defectos del tubo neural, del corazón, de las vías urinarias, labio o paladar hendido, pie zambo), sobre todo por el trimetoprim (inhibe la dihidrofolato reductasa). Debería **evitarse** en el embarazo.'],
   'fuente': f'{S}, p. 1570 (pdf 1594); {A}, p. 427 (pdf 455); {S}, p. 2030 (pdf 2054)'},
  {'tipo': 'perla', 'texto': 'TMP-SMX = **folato** (dos pasos seguidos, por eso es sinérgico) + **interacción con warfarina** (sube el INR). Es de los fármacos que se ven en **mordeduras**, **heridas marinas** y en la **profilaxis de *Pneumocystis*** del trasplantado.',
   'fuente': f'{A_MEC}; {A}, p. 427 (pdf 455); {S}, p. 636 (pdf 660)'},
  {'tipo': 'qa', 'items': [
    ['¿Qué vía bacteriana bloquea el TMP-SMX?', 'La síntesis de **folato** (dos pasos consecutivos).'],
    ['¿Qué interacción importante tiene con la warfarina?', 'Inhibe su metabolismo y **aumenta el INR** (riesgo de sangrado).'],
    ['¿Qué se usa para prevenir *Pneumocystis jirovecii* en el trasplantado?', '**TMP-SMX** (o pentamidina).'],
    ['Mordedura en un paciente alérgico a penicilina: ¿opción?', '**Clindamicina + TMP-SMX** (o fluoroquinolona), y/o doxiciclina.']],
   'fuente': f'{A_MEC}; {A}, p. 427 (pdf 455); {S}, p. 636 (pdf 660); {S}, p. 512 (pdf 536)'},
 ]},

 # ------------------------------------------------------------------ 9
 {'id': 'antifungicos', 'titulo': 'Antifúngicos en cirugía (fluconazol, equinocandinas)', 'bloques': [
  {'tipo': 'p', 'texto': '*Candida* es la **primera causa de infección fúngica invasiva** del hospital. Vive en las **mucosas** (tubo digestivo, vías urinarias) y causa infección cuando se rompe la mucosa. Los antifúngicos que más verás: **fluconazol** (un azol) y las **equinocandinas** (**caspofungina, micafungina, anidulafungina**).',
   'fuente': f'{S}, cap. 11, p. 235 (pdf 259); {SP_FLU}; {SP_CAS}'},
  {'tipo': 'lista', 'titulo': 'Qué cubre', 'items': [
    '***Candida*:** tratamiento inicial de la candidemia en no neutropénicos = **equinocandina**; el **fluconazol** es alternativa en pacientes seleccionados y para **pasar a vía oral** a los 5-7 días si el hongo es sensible y el paciente mejora.',
    '**Anfotericina B:** para infecciones por *Candida* resistente a azoles y equinocandinas, pero es **tóxica**.',
    '***Aspergillus*** (aspergilosis invasiva): **voriconazol**; **no** se recomienda una equinocandina como primera opción.'],
   'fuente': f'{S}, cap. 11, p. 235-236 (pdf 259-260)'},
  {'tipo': 'lista', 'titulo': 'Qué NO cubre', 'items': [
    'Las **equinocandinas no son el tratamiento primario de la aspergilosis**.',
    'Si se usa fluconazol para cambiar de tratamiento, debe haber **sensibilidad documentada** del hongo.'],
   'fuente': f'{S}, cap. 11, p. 235-236 (pdf 259-260)'},
  {'tipo': 'lista', 'titulo': 'Para qué se usa en cirugía (cuándo pensar en *Candida*)', 'items': [
    '**Candidiasis intraabdominal:** el riesgo es alto con **cirugía abdominal reciente, fuga de anastomosis o pancreatitis necrosante**. Tratamiento = **control del foco** (drenaje, desbridamiento o reparación) + antifúngico, con elección similar a la de la candidemia en no neutropénicos.',
    '**Candidemia:** equinocandina; duración **2 semanas** después de cultivos negativos; **retirar el catéter central** si es el origen.',
    '**Profilaxis:** en el trasplante de **páncreas** (y páncreas-riñón) con alto riesgo de infección por hongos (por ejemplo, drenaje entérico del páncreas), la pauta es **cefazolina + fluconazol** (ver Profilaxis).',
    'En peritonitis hospitalaria o posoperatoria se considera cubrir *Candida* (ver Tratamiento).'],
   'fuente': f'{S}, cap. 11, p. 235-236 (pdf 259-260); {S}, cap. 10, p. 210 (pdf 234)'},
  {'tipo': 'lista', 'titulo': 'Efectos adversos / cuidados', 'items': [
    '**Fluconazol:** inhibe enzimas del hígado (CYP): puede subir el **INR** en quien toma **warfarina**.',
    '**Anfotericina B:** su uso está limitado por la **toxicidad**.'],
   'fuente': f'{A}, p. 427 (pdf 455); {S}, cap. 11, p. 235 (pdf 259)'},
  {'tipo': 'perla', 'texto': 'Sospecha *Candida* en la infección **intraabdominal** si hubo **cirugía abdominal reciente, fuga de anastomosis o pancreatitis necrosante**. Se trata con **control del foco + antifúngico** (equinocandina de inicio; fluconazol en pacientes seleccionados), y en candidemia se **retira el catéter central** si es el origen.',
   'fuente': f'{S}, cap. 11, p. 235-236 (pdf 259-260)'},
  {'tipo': 'qa', 'items': [
    ['¿Quiénes tienen más riesgo de candidiasis intraabdominal?', 'Cirugía abdominal **reciente**, **fuga de anastomosis** o **pancreatitis necrosante**.'],
    ['¿Antifúngico inicial en la candidemia de un paciente no neutropénico?', 'Una **equinocandina** (caspofungina, micafungina o anidulafungina).'],
    ['¿Cuándo se puede pasar a fluconazol?', 'A los **5-7 días**, si el paciente mejora y el hongo es **sensible**.'],
    ['Candidemia por catéter central: ¿qué más haces?', '**Retirar el catéter** si se sospecha que es el origen.'],
    ['¿Antifúngico para la aspergilosis invasiva?', '**Voriconazol** (no una equinocandina como primera opción).']],
   'fuente': f'{S}, cap. 11, p. 235-236 (pdf 259-260)'},
 ]},
]
