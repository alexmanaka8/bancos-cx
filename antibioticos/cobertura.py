# Sección "Mapa de cobertura": qué antibiótico cubre qué tipo de germen.
# Cada bloque lleva su fuente. Sigue la misma estructura que trat_abdomen.py (lista TEMAS).
RESUMEN = 'Un mapa de un vistazo: qué antibiótico alcanza a qué grupo de gérmenes (y cuáles son sus "agujeros").'

S = 'Sabiston 21.ª ed.'

# StatPearls (NCBI Bookshelf). Se cita con la abreviatura y el NBK.
SP_PEN = 'StatPearls: Penicillin, NCBI Bookshelf NBK554560 (actualizado 2024)'
SP_AMP = 'StatPearls: Ampicillin, NCBI Bookshelf NBK519569 (actualizado 2026)'
SP_AMC = 'StatPearls: Amoxicillin Clavulanate, NCBI Bookshelf NBK538164 (actualizado 2024)'
SP_BL = 'StatPearls: Beta-Lactam Antibiotics, NCBI Bookshelf NBK545311 (actualizado 2023)'
SP_BLI = 'StatPearls: Beta-Lactamase Inhibitors, NCBI Bookshelf NBK557592 (actualizado 2022)'
SP_CEF = 'StatPearls: Cephalosporins, NCBI Bookshelf NBK551517 (actualizado 2024)'
SP_3G = 'StatPearls: Third-Generation Cephalosporins, NCBI Bookshelf NBK549881 (actualizado 2023)'
SP_FEP = 'StatPearls: Cefepime, NCBI Bookshelf NBK542232 (actualizado 2024)'
SP_ANA = 'StatPearls: Anaerobic Infections, NCBI Bookshelf NBK482349 (actualizado 2026)'
SP_VAN = 'StatPearls: Vancomycin, NCBI Bookshelf NBK459263 (actualizado 2024)'
SP_LIN = 'StatPearls: Linezolid, NCBI Bookshelf NBK539793 (actualizado 2024)'
SP_AMI = 'StatPearls: Aminoglycosides, NCBI Bookshelf NBK541105 (actualizado 2023)'
SP_QUI = 'StatPearls: Quinolones, NCBI Bookshelf NBK557777 (actualizado 2023)'
SP_CIP = 'StatPearls: Ciprofloxacin, NCBI Bookshelf NBK535454 (actualizado 2023)'
SP_LEV = 'StatPearls: Levofloxacin, NCBI Bookshelf NBK545180 (actualizado 2024)'
SP_TMP = 'StatPearls: Trimethoprim-Sulfamethoxazole, NCBI Bookshelf NBK513232 (actualizado 2026)'
SP_MTZ = 'StatPearls: Metronidazole, NCBI Bookshelf NBK539728 (actualizado 2023)'
SP_CLI = 'StatPearls: Clindamycin, NCBI Bookshelf NBK519574 (actualizado 2024)'
SP_BFR = 'StatPearls: Bacteroides Fragilis, NCBI Bookshelf NBK553032 (actualizado 2023)'
SP_ENT = 'StatPearls: Enterococcal Infection, NCBI Bookshelf NBK567759 (actualizado 2026)'
SP_MRS = 'StatPearls: Methicillin-Resistant Staphylococcus aureus, NCBI Bookshelf NBK482221 (actualizado 2025)'
SP_ENB = 'StatPearls: Enterobacter Infections, NCBI Bookshelf NBK559296 (actualizado 2025)'
SP_PRE = 'StatPearls: Preoperative Antibiotic Prophylaxis, NCBI Bookshelf NBK442032 (actualizado 2023)'
SP_BIL = 'StatPearls: Biliary Obstruction, NCBI Bookshelf NBK539698 (actualizado 2022)'
# Tabla institucional de espectro (documento hospitalario, no es libro ni guía): se usa como apoyo cruzado.
CHA = 'Children\'s of Alabama, "Antimicrobial Overview" (Gist-Tapley, Yarbrough, Smelser; actualizado junio 2018), https://www.childrensal.org/sites/default/files/workfiles/antimicrobial/Spectrum_of_Antimicrobial_Treatment.pdf'

TEMAS = [
 {'id': 'como-leer', 'titulo': 'Cómo leer el mapa', 'bloques': [
  {'tipo': 'p', 'texto': 'Este mapa sirve para una sola cosa: ver **de un vistazo** qué antibiótico alcanza a qué grupo de gérmenes. Cada columna es un grupo. Cada fila es un antibiótico. Lo más importante no es lo que cubre, sino **lo que NO cubre** (los "agujeros").',
   'fuente': 'Explicación de la sección (sin dato clínico propio)'},
  {'tipo': 'lista', 'titulo': 'Leyenda', 'items': [
    '✅ = **cubre bien**.',
    '⚠️ = **cubre en parte** o **depende** (del germen concreto, de la resistencia local o de la sensibilidad).',
    '❌ = **no cubre**.',
    '— = **no encontré el dato escrito** en las fuentes que leí, así que no lo afirmo.'],
   'fuente': 'Leyenda propia de la sección'},
  {'tipo': 'lista', 'titulo': 'Qué significa cada grupo de gérmenes', 'items': [
    '**Gram + (estreptococo y *S. aureus* sensible):** los gérmenes de la **piel** y de las heridas limpias, sobre todo ***Staphylococcus aureus*** y estafilococos coagulasa negativos. "Sensible" quiere decir que **no es MRSA**.',
    '**MRSA:** *S. aureus* resistente a la meticilina. Es un *S. aureus* que se hizo **resistente a los β-lactámicos** (penicilinas y cefalosporinas) y a otros antibióticos. Es más grave y difícil de tratar.',
    '**Enterococo:** vive normalmente en el **intestino**. Es un grampositivo que las **cefalosporinas no tocan**. Existe una versión resistente a la vancomicina (**ERV**).',
    '**Gram − entéricos (*E. coli*, *Klebsiella*):** bacilos gramnegativos del **intestino**. Son gérmenes frecuentes en la infección de vía biliar, apéndice y colon.',
    '***Pseudomonas*:** gramnegativo "difícil", Pocos antibióticos lo cubren: por eso tiene su propia columna. Aparece entre los patógenos de las infecciones del sitio quirúrgico.',
    '**Anaerobios (*B. fragilis*):** viven en el **colon**, sin oxígeno. *B. fragilis* es el más importante: es parte de la flora normal del colon y fabrica β-lactamasa.',
    '**BLEE:** enterobacterias (*E. coli*, *Klebsiella*) que fabrican "β-lactamasas de espectro extendido", unas enzimas que **destruyen** muchos β-lactámicos. Por eso fallan varias cefalosporinas y se recurre a los **carbapenémicos**. (No tiene columna propia: se menciona dentro de "Gram − entéricos".)'],
   'fuente': f'{S}, cap. 10, p. 208 (pdf 232); cap. 11, p. 234-235 (pdf 258-259); cap. 12, p. 242 (pdf 266); {SP_MRS}; {SP_ENT}; {SP_BFR}; {SP_BLI}'},
  {'tipo': 'perla', 'texto': 'No existe un antibiótico que cubra todo. Por eso se **combinan**: por ejemplo, una cefalosporina para los gramnegativos **+ metronidazol** para los anaerobios.',
   'fuente': f'{S}, cap. 10, tabla 10.12 (pdf 233-234) y nota n (pdf 235)'},
 ]},

 {'id': 'mapa', 'titulo': 'El mapa: antibiótico por antibiótico', 'bloques': [
  {'tipo': 'tabla', 'cols': ['Antibiótico', 'Gram + (estrepto, S. aureus sensible)', 'MRSA', 'Enterococo', 'Gram − entéricos', 'Pseudomonas', 'Anaerobios'],
   'filas': [
    ['**Penicilina G**', '⚠️ estreptococo sí; *S. aureus* no', '❌', '⚠️ algunos (hay resistencia)', '❌', '❌', '⚠️ gram+ sí; *B. fragilis* no'],
    ['**Ampicilina / amoxicilina**', '⚠️ estreptococo sí; *S. aureus* (β-lactamasa) no', '❌', '✅', '⚠️ solo los que no fabrican β-lactamasa', '❌', '⚠️ gram+ sí; los gram− casi no'],
    ['**Oxacilina / dicloxacilina**', '✅ solo *S. aureus* sensible', '❌', '❌', '❌', '❌', '—'],
    ['**Amoxicilina-clavulánico / ampicilina-sulbactam**', '✅ *S. aureus* sensible', '❌', '✅', '⚠️ amplio, pero hay resistencia (*E. coli*)', '❌', '✅'],
    ['**Piperacilina-tazobactam**', '✅', '❌', '✅', '✅ salvo BLEE', '✅', '✅'],
    ['**Cefazolina**', '✅', '❌', '❌', '⚠️ poca cobertura', '❌', '❌'],
    ['**Cefoxitina**', '⚠️ menos que cefazolina', '❌', '❌', '⚠️ algo más que cefazolina', '❌', '⚠️ *Bacteroides* sí, pero *B. fragilis* con baja sensibilidad'],
    ['**Ceftriaxona**', '⚠️ menos que 1.ª generación', '❌', '❌', '✅ salvo BLEE / AmpC', '❌', '❌'],
    ['**Ceftazidima**', '⚠️ poca', '❌', '❌', '✅', '✅', '❌'],
    ['**Cefepima**', '✅', '❌', '❌', '✅ muchos BLEE le resisten', '✅', '❌'],
    ['**Ertapenem**', '✅', '❌', '—', '✅ incluye BLEE', '❌', '✅'],
    ['**Meropenem / imipenem**', '✅', '❌', '—', '✅ salvo resistentes a carbapenémicos', '✅', '✅'],
    ['**Aztreonam**', '❌', '❌', '❌', '✅ aerobios', '✅', '❌'],
    ['**Vancomicina**', '✅', '✅', '⚠️ si no es ERV', '❌', '❌', '❌ (por vía oral sirve para *C. difficile*)'],
    ['**Linezolid**', '✅', '✅', '✅ incluye ERV', '❌', '❌', '—'],
    ['**Gentamicina**', '⚠️ solo en sinergia con otro', '—', '⚠️ solo en sinergia con ampicilina', '✅', '⚠️ solo en combinación', '❌'],
    ['**Ciprofloxacino**', '⚠️ algunos; neumococo no', '❌', '❌', '✅', '✅', '❌ (se añade metronidazol)'],
    ['**Levofloxacino**', '✅ neumococo sí', '❌', '—', '⚠️ menos potente que cipro', '⚠️ menos que cipro', '❌ (se añade metronidazol)'],
    ['**Metronidazol**', '❌', '❌', '❌', '❌', '❌', '✅ solo anaerobios'],
    ['**Clindamicina**', '✅', '⚠️ si es sensible', '❌', '❌ (se combina con otro)', '❌ (se combina con otro)', '⚠️ gram+ sí; gram− (*B. fragilis*) limitada'],
    ['**TMP-SMX**', '⚠️ no sirve para estreptococo del grupo A', '✅ en piel (fuera de etiqueta)', '❌', '⚠️ algunos', '—', '—']],
   'fuente': f'Penicilina G: {SP_PEN}; {SP_BFR}; {CHA}. '
             f'Ampicilina/amoxicilina: {SP_AMP}; {SP_PEN}; {SP_ANA}; {SP_BLI}; {SP_MRS}. '
             f'Oxacilina/dicloxacilina: {SP_BL}; {CHA}. '
             f'Amoxicilina-clavulánico / ampicilina-sulbactam: {SP_AMC}; {SP_ANA}; {CHA}; {S}, cap. 10, tabla 10.12, nota h (pdf 235). '
             f'Piperacilina-tazobactam: {SP_PEN}; {SP_BL}; {SP_ANA}; {SP_BFR}; {SP_ENB}; {CHA}. '
             f'Cefazolina: {SP_CEF}; {SP_PRE}; {CHA}; {SP_ENT}. '
             f'Cefoxitina: {SP_CEF}; {SP_BFR}; {CHA}; {SP_3G}. '
             f'Ceftriaxona: {SP_CEF}; {SP_3G}; {SP_ENB}; {CHA}; {S}, cap. 10, tabla 10.12, nota n (pdf 235). '
             f'Ceftazidima: {SP_CEF}; {SP_3G}; {CHA}. '
             f'Cefepima: {SP_FEP}; {SP_CEF}; {CHA}. '
             f'Ertapenem: {SP_ANA}; {SP_ENB}; {CHA}. '
             f'Meropenem/imipenem: {SP_ANA}; {SP_ENB}; {SP_BIL}; {CHA}; {S}, cap. 11, p. 234 (pdf 258). '
             f'Aztreonam: {SP_BL}; {CHA}. '
             f'Vancomicina: {SP_VAN}; {SP_ENT}; {CHA}. '
             f'Linezolid: {SP_LIN}; {SP_ENT}; {CHA}. '
             f'Gentamicina: {SP_AMI}; {SP_ENT}; {CHA}. '
             f'Ciprofloxacino: {SP_CIP}; {SP_QUI}; {CHA}; {S}, cap. 10, tabla 10.12 (pdf 233-234). '
             f'Levofloxacino: {SP_LEV}; {SP_QUI}; {S}, cap. 10, tabla 10.12 (pdf 233-234). '
             f'Metronidazol: {SP_MTZ}; {SP_ANA}; {CHA}. '
             f'Clindamicina: {SP_CLI}; {SP_ANA}; {SP_ENT}; {SP_MRS}; {S}, cap. 10, tabla 10.12 (pdf 233-234). '
             f'TMP-SMX: {SP_TMP}; {SP_ENT}. '
             f'MRSA (todos los β-lactámicos): {SP_MRS}; {SP_CEF}.'},
  {'tipo': 'perla', 'texto': 'Lo más fácil de recordar: **vancomicina y linezolid** son los que cubren **MRSA**. **Pip-tazo, cefepima, ceftazidima, meropenem, aztreonam y cipro** cubren *Pseudomonas*. **Metronidazol, carbapenémicos y pip-tazo** son los de **anaerobios**. Y **ninguna cefalosporina** cubre enterococo.',
   'fuente': f'Resumen de la tabla anterior; {SP_CEF}; {SP_ENT}; {SP_VAN}; {SP_LIN}'},
  {'tipo': 'perla', 'texto': 'Esto es **cobertura esperada**, no garantía. La resistencia cambia según el hospital: por eso se mira siempre el **antibiograma local** y el cultivo. Las **enterobacterias resistentes a carbapenémicos (ERC)** son resistentes a casi todos los antibióticos del mapa, incluidos los carbapenémicos.',
   'fuente': f'{S}, cap. 11, p. 234 (pdf 258); {S}, cap. 10, tabla 10.12, nota h (pdf 235)'},
 ]},

 {'id': 'agujeros', 'titulo': 'Los "agujeros" que más se preguntan', 'bloques': [
  {'tipo': 'lista', 'titulo': 'Lo que NO cubren', 'items': [
    '**Las cefalosporinas NO cubren enterococo.** Los enterococos son resistentes de forma natural a las cefalosporinas. Para enterococo, el antibiótico de elección es la **ampicilina** (o vancomicina si es resistente a ampicilina).',
    '**Las cefalosporinas NO cubren MRSA.** La única que lo hace es la de 5.ª generación (**ceftarolina**). Cefazolina, ceftriaxona, cefepima: no.',
    '**Ceftriaxona NO cubre *Pseudomonas*.** De las cefalosporinas de 3.ª generación solo **ceftazidima** (y cefoperazone) la cubren. La **cefepima** (4.ª generación) también.',
    '**Ceftriaxona y cefazolina NO cubren anaerobios** → por eso en cirugía de colon y apéndice se les **suma metronidazol**.',
    '**Cefazolina sola NO sirve** en apendicectomía ni en cirugía colorrectal: allí los gérmenes probables no quedan cubiertos solo con cefazolina. Se usa cefazolina **+ metronidazol**, o cefoxitina, o ertapenem.',
    '**Metronidazol cubre solo anaerobios.** No sirve para gérmenes aerobios (ni *E. coli*, ni *S. aureus*, ni enterococo). Por eso siempre va **acompañado** de otro antibiótico.',
    '**Aztreonam cubre solo gramnegativos aerobios.** No cubre grampositivos ni anaerobios.',
    '**Vancomicina cubre solo grampositivos** (incluye MRSA). No cubre gramnegativos. Por vía IV **no sirve** para *C. difficile*; por vía oral sí (actúa en el intestino).',
    '**Ertapenem NO cubre *Pseudomonas*.** Sirve en el paciente estable **sin riesgo de *Pseudomonas***; en el grave o con riesgo se prefiere meropenem o imipenem. Tampoco cubre MRSA.',
    '**Linezolid NO cubre gramnegativos.**',
    '**Clindamicina sola NO basta para anaerobios:** es limitada contra los gramnegativos (*B. fragilis*). Se recomienda evitarla como único antibiótico para anaerobios.',
    '**Penicilina y ampicilina solas NO cubren *B. fragilis*:** fabrica β-lactamasa. Con un inhibidor (clavulánico, sulbactam, tazobactam) sí.',
    '**Aminoglucósidos (gentamicina) NO cubren anaerobios.**',
    '**Fluoroquinolonas (cipro, levo) NO cubren bien anaerobios:** en las tablas de cirugía se les **añade metronidazol**. Tampoco cubren MRSA.',
    '**Enterobacter y AmpC:** se deben **evitar** las cefalosporinas de 3.ª generación (seleccionan resistencia). Ahí sirve cefepima.',
    '**BLEE:** muchos productores de BLEE son resistentes a la cefepima, y la piperacilina-tazobactam no los cubre de forma fiable. Se usan **carbapenémicos** (ertapenem si es estable).'],
   'fuente': f'{SP_ENT}; {SP_CEF}; {SP_3G}; {SP_PRE}; {S}, cap. 10, tabla 10.12 y notas (pdf 233-235); {SP_MTZ}; {CHA}; {SP_BL}; {SP_VAN}; {SP_ENB}; {SP_ANA}; {SP_BFR}; {SP_LIN}; {SP_FEP}; {SP_AMP}; {SP_AMI}'},
  {'tipo': 'perla', 'texto': 'Regla práctica de la profilaxis de colon: **cefazolina + metronidazol** (o cefoxitina, o ceftriaxona + metronidazol, o ertapenem). La cefazolina cubre la piel y los gramnegativos simples; el metronidazol pone los **anaerobios**.',
   'fuente': f'{S}, cap. 10, tabla 10.12 (pdf 233) y nota n (pdf 235); {SP_PRE}'},
  {'tipo': 'perla', 'texto': 'Discrepancia entre fuentes sobre **cefoxitina**: Sabiston la usa en profilaxis de colon y apéndice (por sus anaerobios), pero StatPearls reporta **baja sensibilidad de *B. fragilis*** a cefoxitina. Por eso en el mapa va como "⚠️ parcial".',
   'fuente': f'{S}, cap. 10, tabla 10.12 (pdf 233); {SP_BFR}; {SP_CEF}'},
 ]},

 {'id': 'germen-por-sitio', 'titulo': 'Qué gérmenes esperar según el sitio', 'bloques': [
  {'tipo': 'tabla', 'cols': ['Sitio', 'Gérmenes que esperas', 'Qué los cubre'],
   'filas': [
    ['**Piel / herida limpia** (hernia, mama, injertos)', '*S. aureus* y estafilococos coagulasa negativos (flora de la piel).', '**Cefazolina** en la mayoría. Si está colonizado por MRSA: añadir **vancomicina**.'],
    ['**Infección necrosante de piel y tejidos blandos**', 'Mixta: estreptococos y *Clostridium* (evolución rápida), o flora mixta, estafilococos y gramnegativos (evolución más lenta). Los anaerobios pesan en la mortalidad.', 'Antibiótico de **amplio espectro** que cubra gram+, gram−, **MRSA** y buenos **anaerobios**. Sabiston siempre añade **clindamicina** (neutraliza toxinas).'],
    ['**Vía biliar** (colecistectomía, colangitis)', 'Bacilos gramnegativos y anaerobios. En colecistectomía también enterococos.', 'Profilaxis en cirugía biliar abierta: cefazolina, cefoxitina, cefotetán, ceftriaxona o ampicilina-sulbactam. Colangitis: **ertapenem** o **pip-tazo** (riesgo bajo); **meropenem, imipenem** o pip-tazo (riesgo alto); o ceftriaxona / cefepima / ceftazidima + **metronidazol**.'],
    ['**Colon y apéndice**', 'Bacilos gramnegativos y anaerobios. En apendicitis perforada: *E. coli* (el más frecuente), *B. fragilis*, enterococos, *Pseudomonas* y *Klebsiella*.', 'Cefazolina **+ metronidazol**, o cefoxitina, o cefotetán, o ampicilina-sulbactam, o ceftriaxona **+ metronidazol**, o ertapenem.'],
    ['**Infección hospitalaria / posoperatoria**', '*S. aureus* (el más frecuente), estafilococos coagulasa negativos, enterococos, *E. coli*, *Enterobacter*, *Pseudomonas*. Pueden ser resistentes: **MRSA**, **ERV**, **ERC**.', 'Hace falta un espectro más amplio, según el cultivo. **MRSA:** vancomicina o linezolid. **ERV:** linezolid o daptomicina. **ERC:** carbapenémicos, tigeciclina, polimixina B, colistina, fosfomicina o aminoglucósidos (a menudo combinados).']],
   'fuente': f'{S}, cap. 10, p. 208 (pdf 232); cap. 11, p. 225-227 (pdf 249-251); cap. 11, p. 234-235 (pdf 258-259); cap. 12, p. 242-243, tabla 12.5 (pdf 266-267); cap. 51, p. 1302 y tabla 51.1 (pdf 1326); cap. 10, tabla 10.12 (pdf 233-234); {SP_BIL}; {SP_VAN}; {SP_LIN}'},
  {'tipo': 'perla', 'texto': 'Truco: en **piel** piensa en **grampositivos** (*S. aureus*); en **abdomen** piensa en **gramnegativos + anaerobios** (flora del intestino). La cefazolina sola alcanza para lo primero; para lo segundo hay que sumar **anaerobios**.',
   'fuente': f'{S}, cap. 12, tabla 12.5 (pdf 267); cap. 10, p. 208 (pdf 232)'},
 ]},

 {'id': 'preguntas-cobertura', 'titulo': 'Preguntas de cobertura (tipo docente)', 'bloques': [
  {'tipo': 'qa', 'items': [
    ['¿Qué antibiótico le agregas a la ceftriaxona para cubrir anaerobios?', '**Metronidazol.** La ceftriaxona no cubre anaerobios (por ejemplo, en cirugía colorrectal se usa ceftriaxona + metronidazol).'],
    ['¿Una cefalosporina cubre enterococo?', '**No.** Los enterococos son resistentes de forma natural a las cefalosporinas. El de elección es la **ampicilina**.'],
    ['¿Qué antibiótico cubre MRSA: ceftriaxona, vancomicina o piperacilina-tazobactam?', '**Vancomicina.** (Linezolid también.) Las cefalosporinas y la pip-tazo no cubren MRSA.'],
    ['¿Qué cefalosporinas cubren *Pseudomonas*?', '**Ceftazidima** y **cefepima.** La ceftriaxona y la cefazolina no.'],
    ['¿Por qué se usa ertapenem y no meropenem en un paciente estable de la comunidad?', 'Porque el ertapenem cubre gramnegativos y anaerobios, incluso BLEE, **pero no cubre *Pseudomonas***. Sirve si el paciente está estable y **sin riesgo de *Pseudomonas***.'],
    ['¿Qué cubre el aztreonam?', '**Solo gramnegativos aerobios.** No cubre grampositivos ni anaerobios.'],
    ['¿Qué cubre el metronidazol?', '**Solo anaerobios.** Siempre va junto a otro antibiótico.'],
    ['¿Por qué la cefazolina sola no sirve en cirugía de colon?', 'Porque **no cubre anaerobios** (ni suficientes gramnegativos). Se le suma metronidazol, o se usa cefoxitina o ertapenem.'],
    ['Un paciente con *E. coli* BLEE: ¿qué familia de antibióticos eliges?', '**Carbapenémicos** (ertapenem si es estable; meropenem o imipenem si está grave). Muchos BLEE son resistentes a la cefepima.'],
    ['¿La vancomicina IV sirve para *C. difficile*?', '**No.** Para *C. difficile* se da **por vía oral**: actúa en el intestino. La vancomicina IV cubre grampositivos (incluye MRSA).']],
   'fuente': f'{S}, cap. 10, tabla 10.12 y nota n (pdf 233-235); {SP_ENT}; {SP_3G}; {SP_ENB}; {SP_BL}; {SP_MTZ}; {SP_PRE}; {SP_VAN}; {SP_FEP}; {SP_LIN}; {SP_CEF}'},
 ]},
]
