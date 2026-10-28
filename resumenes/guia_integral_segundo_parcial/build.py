"""Generate the self-contained second-exam review resource from curated source notes."""
from __future__ import annotations

import html
import json
from pathlib import Path

import markdown


ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_name("guia_integral_segundo_parcial.html")
PLATO = "bibliografia/teorico/unidad_4/seleccion_de_textos_de_platon_2c_2026.md"
ARISTOTLE = "bibliografia/teorico/unidad_5/seleccion_de_textos_aristotelicos_2_2026.md"
FEDRO_APPENDIX = "bibliografia/teorico/unidad_4/seleccion_de_textos_de_platon_2c_2026_apendice.md"

# Each entry is a distinct examinable point. The final field names its primary
# locus; the linked selection or teaching fiche is supplied by the group.
GROUPS = [
    {
        "id": "socrates", "title": "1. Pregunta socrática y definición universal",
        "fiche": "bibliografia/teorico/unidad_4/FICHA_pregunta_socratica_y_definicion_universal_2c_2026.md",
        "primary": PLATO,
        "other": ["bibliografia/teorico/unidad_4/bibliografia_vlastos.md"],
        "points": """
La pregunta primaria «¿qué es x?» || Sócrates busca qué es la piedad, valentía o virtud en cuanto tal: un rasgo único, idéntico y estable que se reconozca en todos sus casos. No pide un ejemplo ni una lista de cualidades, sino la definición de aquello en virtud de lo cual cada caso cuenta como x. || Platón, *Eutifrón* 5c–6e; *Laques* 189e–190c; *Menón* 71d–72c.
*Idéa*, *eîdos* y *ousía* en los diálogos tempranos || *Idéa* y *eîdos* pueden significar aspecto o figura en el uso corriente; en la búsqueda socrática designan el carácter común que una definición debe captar. *Ousía* señala lo que la cosa es. El uso de estos vocablos aquí no autoriza, por sí solo, a atribuir al Sócrates temprano Ideas separadas. || Platón, *Eutifrón* 6d–e; *Menón* 72c–73c; Aristóteles, *Metafísica* I 6, 987b1–14 (testimonio de la diferencia).
Universal, regla de reconocimiento y norma || El *eîdos* funciona como unidad en los múltiples casos y como criterio para juzgar si un acto es piadoso o valiente. Su función es también práctica: saber qué es la virtud orientaría el obrar y permitiría aconsejar cómo adquirirla. La exigencia de definición conecta conocer con actuar sin suponer que una sola fórmula produzca automáticamente virtud. || Platón, *Eutifrón* 6e; *Laques* 189e–190c; *Menón* 70a–71b.
La pregunta secundaria «¿cómo es x?» || Preguntar si la virtud se enseña, se adquiere por ejercicio o es natural pregunta por una propiedad o modo de adquisición. Para Sócrates hay que aclarar primero **qué** es virtud; de otro modo, las respuestas sobre **cómo** es carecen de objeto definido. || Platón, *Menón* 70a–71b; *Hipias mayor* 304d (pasaje discutido en la ficha).
El «enjambre» y la unidad || Enumerar la virtud del hombre, de la mujer, del niño o del gobernante produce un enjambre de virtudes. La definición debe indicar la única forma común por la que todas son virtudes, aunque los ejemplos ayuden a iniciar la indagación. || Platón, *Menón* 71d–73c; *Eutifrón* 5c–6e.
Cómo debe responder una definición || La respuesta debe valer para todos los casos pertinentes, no circularmente presuponer lo definido, y dar una razón que permita distinguir casos auténticos de aparentes. Señalar una acción piadosa sólo ilustra el término; no dice qué hace piadosas a todas las acciones piadosas. || Platón, *Eutifrón* 5c–6e; *Menón* 72a–74a.
*Élenchos* e ignorancia presumida || La refutación contrasta las respuestas del interlocutor con compromisos que él mismo admite, exhibiendo contradicciones y llevando a la aporía. Su resultado inmediato no es una definición positiva: deshace la peor ignorancia, creer saber lo que no se sabe, y dispone a investigar. || Platón, *Menón* 80a–b; *Eutifrón* 5c–6e; ficha de la pregunta socrática.
Universal socrático e Idea platónica || En los diálogos iniciales la definición buscada es un universal inteligible sin afirmación de existencia separada. En los diálogos medios, la Idea es además una realidad suprasensible, estable y distinta de sus instancias sensibles. Esta diferencia de estatus ontológico está formulada retrospectivamente por Aristóteles. || Aristóteles, *Metafísica* I 6, 987b1–14; Platón, *Fedón* 78c–80b.
""",
    },
    {
        "id": "ideas", "title": "2. Las Ideas de los diálogos de madurez",
        "fiche": "bibliografia/teorico/unidad_4/FICHA_caracterizacion_de_las_ideas_en_los_dialogos_de_madurez_soares_2c_2026.md",
        "primary": PLATO,
        "other": ["bibliografia/teorico/unidad_4/grube_el_pensamiento_de_platon_cap_1.md"],
        "points": """
Vocabulario y *hypóthesis* || *Idéa* y *eîdos* adquieren el sentido de Forma inteligible; *ousía* alude al ser que le corresponde. El *Fedón* presenta su existencia como hipótesis de trabajo para explicar conocimiento, estabilidad y causalidad: afirmar la hipótesis no equivale a haber demostrado sin resto todo el sistema. || Platón, *Fedón* 78c–80b; ficha de las Ideas, sección sobre la *hypóthesis*.
Dos perfiles contrapuestos || Las Ideas son en sí, idénticas, invisibles, inteligibles y no sujetas a generación ni corrupción. Las cosas sensibles son múltiples, visibles, compuestas, cambiantes y pueden presentar propiedades contrarias según respecto o comparación. La contraposición es ontológica y epistemológica. || Platón, *Fedón* 78c–79a; *Banquete* 210e–211b.
Afinidad del alma y del cuerpo || El alma, por su invisibilidad y capacidad de inteligir, se asemeja más a lo divino e inmutable; el cuerpo se asemeja a lo visible y mutable. El argumento habla de **afinidad**, no de identidad literal entre alma e Idea, y sustenta la orientación del alma hacia lo inteligible. || Platón, *Fedón* 79a–80b.
Perfección y deficiencia sensible || La Belleza misma es bella sin condiciones ni grados; una cosa bella puede dejar de serlo o ser bella bajo un aspecto y fea bajo otro. La deficiencia del particular no significa que carezca de toda belleza: su belleza es dependiente y parcial respecto del paradigma. || Platón, *Banquete* 210e–211b; *Fedón* 74a–75b.
La Belleza en sí || Es siempre, no nace ni perece, no aumenta ni disminuye, no es bella sólo en cierto lugar, tiempo o relación, ni tiene una parte corporal. Es una en sí y las cosas bellas participan de ella sin alterarla. La «escalera» erótica conduce de cuerpos y prácticas bellas hacia su contemplación. || Platón, *Banquete* 210a–212a.
Extensión de las Ideas || Los textos de madurez mencionan valores, relaciones y otras Formas, pero no ofrecen una lista cerrada que resuelva de qué hay Idea. El *Parménides* volverá problema la extensión respecto de hombres, fuego, agua y objetos despreciados; conviene no inferir una Forma por cada palabra común. || Platón, *Banquete* 211a–b; *Parménides* 130b–e.
Cuatro funciones de la Idea || Es universal inteligible para muchos casos, modelo perfecto que permite evaluarlos, causa explicativa de que reciban una propiedad y objeto de contemplación intelectual. Estas funciones no son sinónimas: que algo sea universal no demuestra por sí solo que exista separado ni cómo causa a sus participantes. || Platón, *Fedón* 74a–75b; *Banquete* 211a–212a; *Parménides* 132d–133a.
Participación, presencia, semejanza || «Participar» expresa que una cosa bella es bella por la Belleza; «presencia» y «comunidad» son otras maneras de nombrar el vínculo, y la «semejanza» enfatiza la relación con un paradigma. Los diálogos no fijan un mecanismo físico de conexión: precisamente esa dificultad anima las críticas del *Parménides*. || Platón, *Fedón* 100c–e (citado en la ficha); *Parménides* 130e–133a.
Motivación ética y política || Si el bien, la justicia y la belleza dependieran sólo de opiniones mudables, faltaría un criterio estable para formar el alma y juzgar la vida común. Las Ideas permiten pensar una medida objetiva para educación y gobierno; la *República* sitúa al Bien en el punto máximo de esa exigencia. || Platón, *Banquete* 210a–212a; *República* VI 504a–509b, VII 517b–520c.
""",
    },
    {
        "id": "sol-linea", "title": "3. Sol, Bien y línea dividida",
        "fiche": "bibliografia/teorico/unidad_4/FICHA_similes_del_sol_y_la_linea_dividida_2c_2026.md",
        "primary": PLATO,
        "other": ["bibliografia/teorico/unidad_4/vallejo_campos_sol_y_linea_dividida.md"],
        "points": """
Marco del libro VI y función de los símiles || La naturaleza del filósofo y su educación culminan en el conocimiento del Bien, objeto más alto que las restantes Ideas. El sol aclara **la función causal del Bien**; la línea distingue **objetos y modos de conocer**. Ambos presuponen la jerarquía entre visible e inteligible que la caverna hará narrativa. || Platón, *República* VI 504a–506d, 506d–511e; VII 514a–517b.
Por qué una analogía y no una definición || Sócrates propone hablar del «hijo» visible, el sol, para aproximarse al «padre», el Bien. La analogía explica relaciones y efectos sin reducir el Bien a astro ni pretender describir exhaustivamente su esencia. || Platón, *República* VI 506d–507a.
Correspondencias del sol || En lo visible: sol, ojo, objetos visibles, luz y visión. En lo inteligible: Bien, alma o intelecto, Ideas, verdad e intelección. El sol permite ver y también contribuye a la generación y crecimiento de lo visible; el Bien hace cognoscibles las Ideas y fundamenta su ser. || Platón, *República* VI 507b–509b.
La visión y su primacía epistémica || Ojo y objeto visible no bastan sin luz: la visión requiere un tercer término. La imagen visual muestra por qué el conocimiento requiere verdad y capacidad cognoscitiva. Es una metáfora cognitiva; no convierte la intelección en percepción ocular. || Platón, *República* VI 507c–508d.
Bien, verdad y ser || El Bien confiere a lo cognoscible verdad y al sujeto potencia de conocer; además, a las Ideas su ser y esencia. Se dice «más allá de la ousía» en dignidad y poder: su trascendencia no equivale a una negación simple de que sea ni a una definición positiva de qué es. || Platón, *República* VI 508e–509b.
Alcance ético político del Bien || Conocer el Bien orienta el uso correcto de los demás saberes y la acción justa de quien gobierna. La línea y la caverna exigen que la educación del filósofo no termine en contemplación privada: la ciudad reclama su retorno. || Platón, *República* VI 504d–505a, VII 517b–520e.
Estructura básica de la línea || Un segmento visible y otro inteligible se dividen nuevamente según imágenes y modelos; a mayor claridad del objeto corresponde mayor claridad del conocimiento. La proporción ordena grados de ser y saber sin convertir los dos subtramos inteligibles en dos clases ontológicas distintas de Ideas. || Platón, *República* VI 509d–510b, 511d–e.
*Eikasía* y *pístis* || La imaginación se dirige a sombras y reflejos; la creencia, a animales, plantas y artefactos de los que esas imágenes son copia. Ambas pertenecen a la *dóxa*, porque conciernen al ámbito visible y cambiante. || Platón, *República* VI 509e–510a, 511d–e.
*Diánoia* y *nóesis* || Las dos son modos de conocer lo inteligible. La *diánoia* matemática parte de supuestos que trata como puntos de partida y usa figuras visibles como imágenes; la *nóesis* dialéctica interroga los supuestos y procede con las Ideas mismas hasta un principio no hipotético. || Platón, *República* VI 510b–511d; VII 532a–534b.
Ascenso y descenso dialécticos || El ascenso toma las hipótesis como peldaños, busca su fundamento y alcanza el principio no hipotético, que ya no depende de un supuesto superior y se presenta como inteligible por sí mismo. El retorno deduce articulaciones y consecuencias desde ese principio; «cancelar» hipótesis es quitarles su carácter de fundamento último, no negar sin examen todos sus contenidos. || Platón, *República* VI 511b–c; VII 532a–533d.
Cuadro conjunto de los cuatro grados || Imágenes → *eikasía*; cosas visibles → *pístis*; inteligibles tratados mediante supuestos e imágenes → *diánoia*; inteligibles comprendidos dialécticamente desde el principio → *nóesis*. La gran división es opinión/conocimiento, y la diferencia interna del inteligible es ante todo metodológica. || Platón, *República* VI 509d–511e, VII 533e–534a.
""",
    },
    {
        "id": "caverna", "title": "4. La caverna: educación y política",
        "fiche": "bibliografia/teorico/unidad_4/FICHA_el_simil_de_la_caverna_2c_2026.md",
        "primary": PLATO,
        "other": ["bibliografia/teorico/unidad_4/guthrie_hist_filo_griega_iv_la_caverna.md"],
        "points": """
Alegoría y condición inicial || La alegoría relata con imágenes la condición de personas sin educación filosófica (*apaideusía*) y el efecto de educarlas. Cadenas, fuego, tabique, sombras y ecos hacen de un orden construido el único mundo conocido para los prisioneros. El relato requiere interpretación, no identificación mecánica de cada objeto con una entidad teórica. || Platón, *República* VII 514a–515c, 517a–b.
Geografía y grados de realidad || Dentro de la caverna hay sombras proyectadas, objetos portados y fuego; fuera, objetos naturales, astros y sol. El ascenso desplaza la mirada desde imágenes hacia aquello de lo que dependen. La relación recuerda la línea, aunque no exige superponer sus cuatro segmentos uno a uno a cada estación del relato. || Platón, *República* VII 514a–516b; VI 509d–511e.
Pasividad y condescendencia || Los encadenados sólo ven lo que se les muestra y compiten por acertar la secuencia de sombras; consienten ese juego porque ignoran su carácter derivado. Su problema no es una falta de agudeza perceptiva sino el tomar apariencia y opinión por realidad y saber. || Platón, *República* VII 515a–c, 516c–d.
Educación como conversión || *Paideía* no introduce visión en un alma ciega: gira el alma entera desde el devenir hacia lo que es. Soltar al prisionero causa dolor, resistencia y desorientación; aprender exige trabajo propio y guía, no mera transmisión de datos. || Platón, *República* VII 515c–516a, 518b–519b.
Gradualidad de la subida || La vista se acostumbra primero a sombras, luego reflejos, objetos, cielo nocturno y finalmente el sol. La secuencia expresa la dificultad de pasar de lo familiar a lo más verdadero y evita exigir una captación inmediata del principio máximo. || Platón, *República* VII 516a–b.
El sol exterior y la Idea del Bien || El sol hace visibles y genera los objetos del exterior; en la interpretación de Sócrates, el Bien es causa de verdad e inteligencia en lo inteligible y hace posible actuar con sabiduría en lo privado y público. El paralelo remite a la analogía del sol. || Platón, *República* VII 516b–c, 517b–c; VI 508e–509b.
Descenso y ruptura de ilusiones || El que vuelve ve mal en la oscuridad y parece torpe a quienes nunca salieron; intentar liberarlos puede provocar hostilidad e incluso violencia. La dificultad es política y pedagógica: las opiniones arraigadas protegen el orden conocido. || Platón, *República* VII 516e–517a.
Obligación de volver y justicia || Los filósofos educados deben gobernar por el bien de la ciudad que los formó, aunque prefieran contemplar. Juzgar «sombras de lo justo» exige haber visto la justicia misma y el Bien; por eso la política platónica recibe una fundamentación metafísica y educativa. || Platón, *República* VII 517d–520e.
Relación con sol y línea || Sol: el principio que permite verdad y vida. Línea: paso de imágenes y opinión a conocimiento inteligible. Caverna: el itinerario vital y colectivo que vuelve costosa esa transición y exige retorno. Las tres figuras articulan ontología, epistemología y educación política. || Platón, *República* VI 506d–511e; VII 514a–521d.
""",
    },
    {
        "id": "reminiscencia", "title": "5. Reminiscencia en Menón, Fedón y Fedro",
        "fiche": "bibliografia/teorico/unidad_4/FICHA_reminiscencia_2c_2026.md",
        "primary": PLATO,
        "other": [FEDRO_APPENDIX, "bibliografia/teorico/unidad_4/bibliografia_sobre_reminiscencia_vigo.md"],
        "points": """
La tesis y sus condiciones || Aprender puede describirse como recordar un saber anterior a la vida encarnada. Hace falta que el alma haya conocido antes, que un encuentro presente provoque el recuerdo y que haya distancia entre lo recordado y la ocasión sensible. La tesis enlaza una explicación epistemológica con la preexistencia del alma. || Platón, *Menón* 81a–86c; *Fedón* 72e–76a; *Fedro* 249b–c (apéndice).
La paradoja del *Menón* || Si se conoce lo buscado, parece inútil investigar; si se lo ignora del todo, parece imposible reconocer la respuesta. Sócrates responde con la reminiscencia: puede buscarse algo sin tener de ello conocimiento explícito actual, y el examen reactiva recursos latentes. || Platón, *Menón* 80d–81e.
El sirviente y el interrogatorio || El problema geométrico del cuadrado lleva al sirviente de una respuesta confiada al reconocimiento de su error y luego a opiniones verdaderas obtenidas mediante preguntas. La escena ilustra la posibilidad de avanzar por investigación, no demuestra que el sirviente ya posea ciencia acabada ni que no necesite más trabajo. || Platón, *Menón* 82b–85c.
Esfuerzo, opinión y conocimiento || El interrogatorio da ocasión al recuerdo; la reiteración y la justificación deben «atar» las opiniones verdaderas para convertirlas en conocimiento estable. La aporía inicial es productiva porque reemplaza una falsa seguridad por disposición a indagar. || Platón, *Menón* 84a–86c; 97e–98a (pasaje citado en la ficha).
El giro del *Fedón* || Allí el argumento se concentra en la Idea de Igualdad: las cosas iguales evocan lo Igual en sí, que es distinto de ellas. El interés central es explicar cómo juzgamos insuficientes a los iguales sensibles y apoyar que conocíamos la Idea antes de percibirlos. || Platón, *Fedón* 72e–76a.
Leños iguales y copresencia de opuestos || Dos leños pueden parecer iguales bajo una comparación y desiguales bajo otra; lo Igual en sí nunca resulta desigual. La percepción ofrece la ocasión, pero no la norma perfecta con la que advertimos que los casos sensibles «aspiran» a la igualdad y fallan. || Platón, *Fedón* 74a–75b.
Conocimiento anterior y preexistencia || Para reconocer la deficiencia de los iguales sensibles frente a lo Igual, el alma debió conocer la Idea antes de sus primeras percepciones. El razonamiento apunta a la preexistencia del alma; por sí solo no prueba su supervivencia posterior a la muerte. || Platón, *Fedón* 74c–76a.
Tipos y alcance del recuerdo || El *Fedón* distingue recordar algo a partir de algo semejante o desemejante; en ambos casos se reconoce la distancia entre señal y objeto recordado. Que todos usen comparaciones no implica que todos articulen reflexivamente la Idea como el filósofo: hay grados de recuerdo y de claridad. || Platón, *Fedón* 73c–75a; ficha de reminiscencia.
El mito del carro alado || En el *Fedro* el alma divina sigue sin dificultad el orden inteligible; la humana, con auriga y caballos en tensión, alcanza una visión desigual y puede caer. La verdad se vincula con la contemplación previa de las Ideas, pero el retorno a ellas es trabajoso. || Platón, *Fedro* 247c–e y 249b–c (apéndice); mito de 246a–249d explicado en la ficha.
Belleza, eros y recuerdo || La belleza sensible del amado conserva un fulgor que suscita recuerdo de la Belleza contemplada antes. El eros puede elevar el alma desde la conmoción visible a una orientación filosófica; otras Ideas dejan huellas sensibles menos brillantes. || Platón, *Fedro* 250a–d (apéndice); 249d–251a explicado en la ficha.
Recuerdo parcial y dialéctica || Recordar puede ser una reacción prerreflexiva ante una semejanza o un trabajo filosófico de reunir lo múltiple bajo un género y dividirlo según especies. En el *Fedro* la reminiscencia abre un puente hacia los procedimientos de reunión y división de los diálogos posteriores, sin identificar sin más mito y método. || Platón, *Fedro* 249b–c (apéndice); 265d–266b comentado en la ficha.
""",
    },
    {
        "id": "parmenides", "title": "6. Parménides y autocrítica de las Formas",
        "fiche": "bibliografia/teorico/unidad_4/FICHA_criticas_a_las_ideas_en_el_parmenides_de_platon_2c_2026.md",
        "primary": PLATO,
        "other": ["bibliografia/teorico/unidad_4/cordero_la_autocritica_del_parmenides_2016_pp_61_88.md"],
        "points": """
Lugar, personajes y estructura || El diálogo tardío pone al joven Sócrates frente a Zenón y Parménides. Primero discute la multiplicidad sensible; luego Parménides somete las Formas a objeciones; la larga tercera parte ensaya hipótesis sobre lo uno. El hilo es cómo pensar unidad y multiplicidad sin destruir la inteligibilidad. || Platón, *Parménides* 127d–135d (selección); 135d–166c (estructura consignada en ficha).
Zenón y la respuesta de Sócrates || Zenón arguye que, si hay muchos, las mismas cosas serán semejantes y desemejantes, una contrariedad imposible. Sócrates replica que los sensibles pueden participar de Formas contrarias bajo distintos respectos; lo sorprendente sería hallar esa contrariedad en las Formas en sí mismas. || Platón, *Parménides* 127e–130a.
Extensión eidética || Sócrates admite con seguridad Formas de semejanza, uno, justicia y belleza; vacila ante hombre, fuego y agua y rechaza pelo, barro y suciedad. Parménides le reprocha que el desprecio de lo ordinario decida la ontología. El diálogo deja abierta la extensión, que los textos medios no habían fijado. || Platón, *Parménides* 130a–e.
El dilema de la participación || Si una Forma una está en muchos participantes, ¿está entera en cada uno o dividida en partes? La primera opción parece multiplicarla o separarla de sí; la segunda amenaza su indivisibilidad y produce paradojas, como las partes de Grandeza. La crítica depende de tomar «participar» en sentido casi espacial. || Platón, *Parménides* 130e–131e.
Grandeza y primer regreso || Al ver muchos grandes se postula una Grandeza una «sobre» ellos. Si la Grandeza es ella misma grande (autopredicación) y ninguna cosa explica por sí sola su propiedad (no identidad), la Forma y sus participantes requieren otra Grandeza, y así indefinidamente. La regresión pone a prueba la combinación de supuestos, no prueba aisladamente que toda Forma sea imposible. || Platón, *Parménides* 132a–b.
La Forma como pensamiento || Sócrates propone que cada Forma sea un pensamiento del alma; Parménides objeta que el pensamiento debe ser de algo que es y es uno, y que convertir la Forma en pensamiento vuelve también pensamientos a los participantes. La salida no explica aún la relación de uno y muchos. || Platón, *Parménides* 132b–c.
Paradigma y segundo regreso || Si las Formas son modelos y los sensibles copias semejantes, la semejanza recíproca entre modelo y copia parece requerir otra Forma común. La semejanza ordinaria reintroduce el problema que el paradigma buscaba resolver; una respuesta exige precisar el tipo de relación, no limitarse a repetir «se parece». || Platón, *Parménides* 132d–133a.
Separación y cognoscibilidad || Si las relaciones entre Formas sólo vinculan Formas, y las relaciones sensibles sólo cosas sensibles, el conocimiento humano parece no alcanzar las Formas; incluso el saber divino quedaría aislado de lo humano. Es una consecuencia extrema del modo rígido de entender la separación. || Platón, *Parménides* 133a–134e.
Necesidad de las Formas || Parménides concluye que, pese a las dificultades, negar Formas estables impediría fijar hacia qué se dirige el pensamiento y destruiría la dialéctica. La tarea es elaborar mejor su relación con lo múltiple, no abandonar la investigación. || Platón, *Parménides* 135a–d.
""",
    },
]

GROUPS.extend([
    {
        "id": "aristoteles-critica", "title": "7. Aristóteles y las Ideas platónicas",
        "fiche": "bibliografia/teorico-practico/FICHA_introduccion_a_aristoteles_08_10_2026.md",
        "primary": ARISTOTLE,
        "other": ["bibliografia/teorico-practico/vigo_aristoteles_una_introduccion_pp_1_13.md"],
        "points": """
Contexto y biografía intelectual || Aristóteles estudió en la Academia de Platón, luego desarrolló su propia investigación y fundó el Liceo. La ficha sitúa su filosofía en esa interlocución crítica: comparte la exigencia de conocimiento universal, pero cuestiona que las Formas separadas expliquen los individuos sensibles. || Aristóteles, *Metafísica* I 6–9 (testimonio y crítica); Diógenes Laercio, *Vidas* V 1 (selección, texto 1).
Escritos exotéricos y esotéricos || Los diálogos y escritos dirigidos a un público amplio suelen llamarse exotéricos; los tratados de trabajo escolar conservados, esotéricos. Su forma condensada y a veces reiterativa obliga a reconstruir contexto y argumentos, evitando leer cada tratado como exposición definitiva y homogénea. || Aristóteles, *Sobre la filosofía* fr. 13a; *Metafísica* I 9; ficha introductoria, sección «Los escritos aristotélicos».
La hipótesis evolucionista || Jaeger propuso una evolución desde un Aristóteles más platónico a uno más autónomo. La ficha presenta la cuestión como debate interpretativo, no como regla para ordenar automáticamente todas las tesis ni resolver tensiones entre *Categorías* y *Metafísica*. || Ficha introductoria, «La cuestión de la evolución»; Aristóteles, *Metafísica* I 9.
Duplicación de entidades || La primera crítica de *Metafísica* I 9 dice que las Ideas agregan a los sensibles otras entidades casi homónimas, como si contar las cosas fuera más fácil al duplicarlas. Postular una Forma separada exige mostrar qué explica, no sólo nombrar un modelo adicional. || Aristóteles, *Metafísica* I 9, 990b1–8.
Argumentos que prueban poco || Los argumentos desde la ciencia muestran que hay objetos comunes y estables de conocimiento, pero no que deban existir como Ideas separadas. Aristóteles acepta el lugar cognoscitivo de lo universal y rechaza la inferencia ontológica platónica. || Aristóteles, *Metafísica* I 9, 990b8–17; *Sobre las Ideas*, argumento de las ciencias (selección, texto 3).
Argumentos que prueban demasiado || Si el mismo razonamiento se aplica a toda ciencia, también fuerza Ideas de artefactos, accidentes, negaciones o relaciones que los platónicos no quieren admitir. La metodología no coincide con su extensión eidética. || Aristóteles, *Metafísica* I 9, 990b9–22; *Sobre las Ideas* (selección, textos 3–4).
La crítica principal: ineficacia causal || Las Ideas separadas no causan el movimiento ni el cambio de las cosas; llamar «participación» a la relación carece de explicación suficiente. Tampoco basta decir que son paradigmas: hay que mostrar cómo un individuo llega a ser lo que es. || Aristóteles, *Metafísica* I 9, 991a8–b9.
""",
    },
    {
        "id": "sobre-ideas", "title": "8. Sobre las Ideas: reconstrucción y crítica",
        "fiche": "bibliografia/teorico-practico/FICHA_criticas_a_los_platonicos_ii_08_10_2026.md",
        "primary": ARISTOTLE,
        "other": ["bibliografia/teorico-practico/di_camillo_aristoteles_historiador_criticas_a_los_platonicos.md"],
        "points": """
Estado fragmentario y relación con *Metafísica* || *Sobre las Ideas* no se conserva como libro completo: los fragmentos transmitidos desarrollan argumentos que *Metafísica* I 9 alude de modo comprimido. Hay que distinguir la voz platónica reconstruida, la objeción de Aristóteles y la evaluación posterior del intérprete. || Aristóteles, *Sobre las Ideas*, fragmentos I, II y IV (selección, textos 3–5); *Metafísica* I 9, 990b8–17.
Las ciencias: unidad del objeto || El argumento platónico parte de que cada ciencia trata algo uno, idéntico y determinado, distinto de particulares indefinidos y cambiantes; concluye que hay una Idea eterna como objeto y modelo. La medicina se ocupa de la salud, la geometría de lo igual, no sólo de casos individuales. || Aristóteles, *Sobre las Ideas*, fr. I.A (selección, texto 3).
Las ciencias: objeción doble || Aristóteles concede un objeto común de ciencia, pero eso prueba **poco** para la separación; si se generaliza, prueba **demasiado**, pues incluye productos de artes y otros casos incómodos. Una conclusión universal no equivale a una Forma trascendente. || Aristóteles, *Sobre las Ideas*, fr. I.B (selección, texto 3).
Lo uno sobre lo múltiple || De múltiples hombres se predica «hombre» sin que el predicado sea idéntico a uno de ellos: el platónico infiere un Hombre en sí aparte. Aristóteles responde que basta un universal predicable; la misma pauta aplicada a «no hombre» generaría Formas negativas y heterogéneas. || Aristóteles, *Sobre las Ideas*, fr. II.A–B (selección, texto 4).
El tercer hombre || Si hombres particulares son hombres por una Idea y la Idea misma es hombre, habrá que explicar lo común a todos con una tercera entidad, y así al infinito. La regresión combina autopredicación, separación y no identidad; obliga a precisar qué quiere decir que la Idea es ejemplar de su propiedad. || Aristóteles, *Sobre las Ideas*, fr. IV.ii (selección, texto 5); Platón, *Parménides* 132a–133a.
Balance || La crítica no rechaza que el saber alcance lo universal; rechaza que el universal deba ser una entidad separada y causalmente inoperante. Su alternativa se aclarará con la *ousía* como forma inmanente y principio de unidad del individuo. || Aristóteles, *Metafísica* I 9, 991a8–b9; VII 16–17.
""",
    },
    {
        "id": "ser", "title": "9. Los sentidos de «ser» en Metafísica",
        "fiche": "bibliografia/teorico/unidad_5/FICHA_sentidos_de_ser_15_10_2026.md",
        "primary": ARISTOTLE,
        "other": ["bibliografia/teorico/unidad_5/reale_guia_metafisica_significados_del_ser_pp_137_141.md"],
        "points": """
Qué investiga la *Metafísica* || La filosofía primera estudia el ser en tanto ser y sus atributos, no un recorte particular como cantidad o movimiento. El ser se dice de muchas maneras, por lo que la investigación debe atender a sus sentidos y a su unidad referencial. || Aristóteles, *Metafísica* IV 1, 1003a21–32; IV 2, 1003a33–b19.
Por sí y por accidente || «El hombre es músico» puede expresar que a un sujeto le ocurre ser músico; ese vínculo contingente no define qué es hombre. El ser por accidente depende de encuentros fortuitos y no constituye el objeto principal de una ciencia demostrativa. || Aristóteles, *Metafísica* V 7, 1017a7–19; VI 2, 1026b2–27 (comentado en ficha).
Ser por sí y categorías || «Ser por sí» se articula según las figuras de la predicación: qué es, cuánto, cómo, respecto de qué, dónde, cuándo y otras categorías. No hay un género unívoco «ser» del que todas sean especies; la entidad ocupa un lugar primero. || Aristóteles, *Metafísica* V 7, 1017a22–30; *Categorías* 4, 1b25–2a10.
Categoría no equivale a accidente || Una categoría es un modo fundamental de predicar o significar lo que es; la primera es *ousía*. Un accidente es una determinación que se da en un sujeto, o un vínculo contingente en ciertos contextos. Por eso ni «categoría» significa «accidente» ni todas las categorías son accidentes. || Aristóteles, *Categorías* 2, 1a20–b9; 4, 1b25–2a10; *Metafísica* V 7.
Unidad focal en la *ousía* || Algo se llama «ser» porque es entidad, cantidad de una entidad, cualidad de ella, afección, privación o proceso relacionado con ella. La relación *pròs hén* reúne los sentidos como «sano» remite a salud; no los reduce a uno solo ni los vuelve meros homónimos. || Aristóteles, *Metafísica* IV 2, 1003a33–b19; VII 1, 1028a10–31.
Verdadero y falso || «Es» puede significar que una afirmación es verdadera y «no es» que es falsa. En el enunciado y el pensamiento se unen o separan términos según estén unidos o separados en las cosas; la verdad no es una nueva entidad situada junto a las categorías. || Aristóteles, *Metafísica* V 7, 1017a31–35; IX 10, 1051b1–17.
Potencia y acto || Algo es en potencia si puede llegar a una determinación que todavía no ejerce; es en acto cuando la realiza. La misma palabra «ser» designa así modos distintos de actualidad, como quien sabe sin usar su saber y quien lo está ejercitando. || Aristóteles, *Metafísica* V 7, 1017a35–b9; IX 6–8 (exposición de la ficha).
Prioridad del acto || El acto orienta e identifica la potencia: una capacidad se describe por aquello que puede realizar. En los procesos naturales la forma y la función actual explican el desarrollo; la prioridad es explicativa y ontológica, aunque una potencia individual preceda temporalmente a su propia actualización. || Aristóteles, *Metafísica* IX 8, 1049b4–1051a3 (desarrollado en ficha); V 7.
""",
    },
    {
        "id": "categorias", "title": "10. Ousía en Categorías: mapa completo",
        "fiche": "bibliografia/teorico/unidad_5/FICHA_de_clase_ousia_en_categorias_19_10_2026.md",
        "primary": ARISTOTLE,
        "other": ["bibliografia/teorico/unidad_5/bibliografia_ousia_en_categorias.md"],
        "points": """
Dos preguntas que conviene separar || «¿Qué cosas son *ousíai*?» identifica entidades: *Categorías* responde, en primer término, este hombre y este caballo. «¿Cuál es la *ousía* de esta cosa?» indaga qué la hace ser lo que es: será el centro de *Metafísica* VII. Mezclar ambas preguntas oscurece la diferencia entre los tratados. || Aristóteles, *Categorías* 5, 2a11–19; *Metafísica* VII 1, 1028b2–4.
Homonimia || Dos cosas son homónimas si comparten nombre pero difiere el enunciado de su entidad: «viviente» dicho de un hombre y de su retrato. «Ser» presenta una pluralidad especial de sentidos relacionados con la *ousía*, no una mera coincidencia verbal entre significados inconexos. || Aristóteles, *Categorías* 1, 1a1–6; *Metafísica* IV 2, 1003a33–b19.
Sinonimia y paronimia || Son sinónimas en el sentido aristotélico las cosas con nombre y definición común, como hombre y buey llamados «vivientes»; no se trata del uso moderno de dos palabras equivalentes. Son parónimas las cosas denominadas por derivación, como «gramático» de «gramática». || Aristóteles, *Categorías* 1, 1a6–15.
Dicho con combinación o sin ella || «Hombre», «blanco» y «corre» aislados no afirman verdad o falsedad; «el hombre corre» combina términos y puede ser verdadero o falso. Esta distinción prepara la lista de categorías, que clasifica expresiones sin combinación, y la cuestión de la predicación. || Aristóteles, *Categorías* 2, 1a16–19; 4, 1b25–2a10.
Los dos criterios del capítulo 2 || «Se dice de un sujeto» nombra predicación de un universal acerca de algo; «está en un sujeto» nombra inherencia, dependencia de una cosa que no puede subsistir aparte de aquello en que se da. Al cruzarlos aparecen cuatro posiciones, que no deben confundirse con las diez categorías. || Aristóteles, *Categorías* 2, 1a20–b9.
Primera posición: sustancia segunda || «Hombre» se dice de este hombre, pero no está en él como el blanco en un cuerpo. Es especie universal; «animal» es su género. En *Categorías* ambos son *ousíai* segundas por indicar qué es la sustancia primera. || Aristóteles, *Categorías* 2, 1a20–21; 5, 2a11–19.
Segunda posición: accidente particular || Este blanco concreto está en este cuerpo y no se dice de otro sujeto. Es individual, pero depende ontológicamente de aquello en que está. Su particularidad no lo transforma en sustancia primera. || Aristóteles, *Categorías* 2, 1a23–28.
Tercera posición: accidente universal || El conocimiento está en el alma y se dice de la gramática como un tipo de conocimiento. Combina inherencia y predicabilidad. Así se ve por qué «universal» no significa automáticamente «sustancia». || Aristóteles, *Categorías* 2, 1a29–b3.
Cuarta posición: sustancia primera || Este hombre o este caballo ni se dice de otro sujeto ni está en otro sujeto; sirve de sujeto último para especies, géneros y accidentes. Es individuo numéricamente uno. Sin sustancias primeras las restantes determinaciones no podrían darse. || Aristóteles, *Categorías* 2, 1b3–9; 5, 2a11–b6.
Las diez categorías || Entidad, cantidad, cualidad, relación, lugar, tiempo, posición, estado o posesión, acción y pasión son figuras de lo dicho sin combinar. Son modos básicos de significar y clasificar, no diez propiedades simultáneas de cada cosa ni diez accidentes. || Aristóteles, *Categorías* 4, 1b25–2a10.
Por qué la *ousía* es primera || Las demás determinaciones dependen de sustancias primeras como sujetos de predicación o inherencia; «blanco» requiere algo blanco. «Hombre», en cambio, identifica qué es el individuo y por eso es sustancia segunda, no accidente. La prioridad aquí se entiende desde la función de sujeto. || Aristóteles, *Categorías* 5, 2a11–b6.
Especie antes que género || «Hombre» informa con más precisión qué es Sócrates que «animal»: la especie está más próxima al individuo. Entre las sustancias segundas, por eso la especie es más sustancia que el género, aunque ambas se predican de muchas sustancias primeras. || Aristóteles, *Categorías* 5, 2b7–22.
«Esto» determinado y sin gradación || La sustancia primera designa un *tóde ti*, un este determinado; un individuo no es «más hombre» o «menos hombre» que otro en cuanto a su sustancia. Grados como más blanco o menos blanco pertenecen a cualidades. || Aristóteles, *Categorías* 5, 3b10–24.
Contrarios: dos afirmaciones distintas || La sustancia no tiene un contrario sustancial, pero el mismo individuo puede admitir accidentes contrarios en momentos diferentes: estar sano y enfermo, caliente y frío. Esto no significa que sea simultáneamente contrarios bajo el mismo respecto. || Aristóteles, *Categorías* 5, 3b24–4a21.
Lo que el tratado todavía no dice || *Categorías* no explica la sustancia primera con el par materia/forma ni llama a la forma inmanente sustancia primera. Su jerarquía de individuo, especie y género responde sobre todo a sujeto y predicación. La explicación causal de por qué el individuo es lo que es se profundiza en *Metafísica* VII. || Aristóteles, *Categorías* 5; *Metafísica* VII 3, 16–17.
""",
    },
    {
        "id": "metafisica", "title": "11. Ousía en Metafísica VII: explicación paso a paso",
        "fiche": "bibliografia/teorico/unidad_5/FICHA_de_clase_ousia_en_metafisica.md",
        "primary": ARISTOTLE,
        "other": ["bibliografia/teorico/unidad_5/bibliografia_sobre_ousia_en_metafisica_vigo.md"],
        "points": """
De «¿qué es ser?» a «¿qué es ousía?» || La investigación del ser sigue siendo aporética, pero los múltiples sentidos de ser se ordenan focalmente a la entidad; por eso la pregunta antigua por lo que es se concentra en qué es la *ousía*. Concentrar la investigación no borra los demás sentidos ni los identifica con la entidad. || Aristóteles, *Metafísica* IV 2, 1003a33–b19; VII 1, 1028b2–7.
Prioridad lógica || La definición de cantidades, cualidades y otros predicados termina remitiendo a una entidad de la que son; la entidad puede definirse sin introducirlos como soporte previo. «Primero» significa aquí prioridad en el *lógos*, no que los accidentes carezcan de significado. || Aristóteles, *Metafísica* VII 1, 1028a31–b2.
Prioridad gnoseológica || Conocer **qué es** una cosa da una comprensión más precisa que conocer sólo cómo es. El conocimiento causal de su entidad esclarece sus propiedades; ello recuerda la pregunta socrática, aunque Aristóteles no exige ignorar toda propiedad hasta poseer una definición final. || Aristóteles, *Metafísica* VII 1, 1028a35–b2.
Prioridad temporal u ontológica || La entidad puede subsistir separada en un sentido en que los demás predicados no: una blancura depende de algo blanco. El pasaje admite interpretación sobre el sentido temporal exacto, pero la asimetría de dependencia es la clave que destaca la ficha. || Aristóteles, *Metafísica* VII 1, 1028a31–b2.
Alcance del libro VII || Aristóteles reconoce entidades sensibles corruptibles, sensibles incorruptibles y suprasensibles incorruptibles. El libro VII se concentra en las sensibles, especialmente seres naturales; el examen específico del primer motor pertenece al XII. No trasladar sin más rasgos de uno a otro tipo. || Aristóteles, *Metafísica* VII 2, 1028b8–27; XII 1, 1069a30–b2.
De las opiniones a cuatro candidatos || VII 2 releva propuestas de entidades sensibles, límites geométricos, números e Ideas. VII 3 formula esencia, universal, género y sujeto; al analizar el sujeto como materia, forma o compuesto, agrupar género con universal e identificar forma con esencia, quedan cuatro candidatos: materia, compuesto, forma y universal. || Aristóteles, *Metafísica* VII 2, 1028b8–27; VII 3, 1028b33–1029a7.
Sujeto o sustrato: criterio insuficiente || *Hypokeímenon* es aquello de lo que se predica lo demás y que subyace a los cambios. Si bastara ser sustrato último, la materia indeterminada sería la entidad por excelencia; Aristóteles exige además determinación y separación. || Aristóteles, *Metafísica* VII 3, 1029a1–30.
La materia y su indeterminación || La materia considerada por sí, apartada analíticamente de toda forma, no es un «esto», cantidad o cualidad definida. Como potencia de recibir forma, no explica sola la unidad y lo que la cosa es. El bronce de una estatua es materia próxima, ya determinada; no debe confundirse con materia absolutamente indeterminada. || Aristóteles, *Metafísica* VII 3, 1029a20–30; ficha de *Ousía en Metafísica*.
Compuesto: entidad concreta || Este caballo, materia organizada por una forma, es determinado y posee independencia ontológica: por eso es más entidad que la materia. Aristóteles, sin embargo, busca el principio que hace que ese individuo sea un caballo; el compuesto es entidad **por su forma**. || Aristóteles, *Metafísica* VII 3, 1029a27–33; VII 17, 1041b5–9.
Sentidos de «separado» || El individuo es separado porque existe con relativa independencia de sus accidentes; la forma sensible no es una Idea platónica en otro mundo, sino principio inmanente pensable por abstracción. Llamar «separada» a la forma en este contexto no debe convertirla en entidad extramental desligada de sus individuos. || Aristóteles, *Metafísica* VII 3, 1029a27–33; VII 16, 1040b26–1041a5; ficha de *Ousía en Metafísica*.
Más conocido para nosotros y por naturaleza || Comenzamos por individuos sensibles, más accesibles a nosotros, para remontar a causas y principios, más cognoscibles por sí. Que el análisis parta del compuesto no significa que éste sea la explicación última de su propia unidad. || Aristóteles, *Metafísica* VII 3, 1029b3–12; I 1–2.
Esencia: *tò ti ên eînai* || La expresión nombra «lo que era ser» una cosa: aquello que una definición expresa de ella en cuanto tal, sin añadir rasgos accidentales. En los seres naturales examinados, la forma es esencia porque determina qué es el individuo y qué funciones puede cumplir. || Aristóteles, *Metafísica* VII 4–6 (explicados en ficha); VII 17, 1041b5–9.
El universal no es entidad || Lo universal se predica de muchos; la entidad de cada individuo, en cambio, debe ser una y propia de ese individuo. Un género común no puede ser la unidad intrínseca que organiza numéricamente a varios seres a la vez, ni subsistir aparte como duplicado platónico. || Aristóteles, *Metafísica* VII 16, 1040b16–1041a5.
Forma inmanente, unidad y acto || La forma organiza materiales en un todo con función propia y hace actual lo que la materia podía ser. La sílaba no es mera suma de letras, como un viviente no es mero montón de elementos. La analogía de la sílaba aclara la causa formal; no afirma que una sílaba sea una *ousía* viva. || Aristóteles, *Metafísica* VII 17, 1041b11–33.
La forma como causa || Preguntar «¿por qué estos materiales son una casa?» pide aquello por lo que la materia constituye tal cosa. Para el individuo natural, la forma es causa de que sea lo que es; la explicación atiende a la organización y función internas, no a una Idea remota que sólo comparta nombre. || Aristóteles, *Metafísica* VII 17, 1041b5–9, 1041b25–33.
Cinco rasgos para repasar || Sustrato, separación, determinación, unidad intrínseca y acto orientan la evaluación de candidatos. La materia satisface sólo sustrato; el compuesto es un «esto» efectivo; la forma explica su unidad y actualidad; el universal no es causa individual suficiente. Los rasgos se articulan, no forman una lista mecánica independiente del argumento. || Aristóteles, *Metafísica* VII 3, 16–17; ficha de *Ousía en Metafísica*, síntesis final.
*Categorías* frente a *Metafísica* || En *Categorías* es primera la entidad individual y especie/género son entidades segundas; en VII la forma inmanente es primaria como causa de que el compuesto sea lo que es, mientras que universal y género no son *ousía*. La diferencia de pregunta y criterio explica la tensión sin fusionar las dos listas de propiedades. || Aristóteles, *Categorías* 5, 2a11–19; *Metafísica* VII 3, 16–17.
""",
    },
])


def inline(value: str) -> str:
    """Render limited emphasis while keeping all authoring text escaped."""
    return markdown.markdown(value.strip(), extensions=[]).removeprefix("<p>").removesuffix("</p>")


def parse_points(raw: str):
    for line in raw.strip().splitlines():
        if not line.strip():
            continue
        pieces = [part.strip() for part in line.split("||")]
        if len(pieces) != 3:
            raise ValueError(f"Point needs title, explanation and locus: {line[:100]}")
        yield pieces


def rel_link(path: str, label: str) -> str:
    if not (ROOT / path).is_file():
        raise FileNotFoundError(path)
    return f'<a href="../../{html.escape(path, quote=True)}">{html.escape(label)}</a>'


nav = "\n".join(f'<a href="#{g["id"]}">{html.escape(g["title"])}</a>' for g in GROUPS)
chapters = []
count = 0
for group in GROUPS:
    refs = [rel_link(group["fiche"], "Ficha de clase"), rel_link(group["primary"], "Selección primaria")]
    refs += [rel_link(path, "Apéndice de Fedro" if path == FEDRO_APPENDIX else "Lectura complementaria") for path in group["other"]]
    cards = []
    for title, body, locus in parse_points(group["points"]):
        count += 1
        # A few loci are provided by the teaching fiche outside the curated excerpt.
        selection = group["primary"]
        if "(apéndice)" in locus:
            selection = FEDRO_APPENDIX
        if any(marker in locus for marker in ("ficha de", "ficha introductoria", "ficha de *", "Ficha de")) and not any(marker in locus for marker in ("*República*", "*Fedón*", "*Categorías*", "*Metafísica*", "*Parménides*", "*Sobre las Ideas*", "*Menón*", "*Fedro*")):
            selection = group["fiche"]
        cards.append(f'''<article class="point" id="p{count}" tabindex="-1"><h3><span class="number">{count:03d}</span> {inline(title)}</h3><p>{inline(body)}</p><p class="locus"><strong>Fuente primaria / locus:</strong> {inline(locus)} · {rel_link(selection, "abrir selección") if selection != group['fiche'] else ''} · {rel_link(group['fiche'], "ver ficha")}</p></article>''')
    chapters.append(f'''<section class="chapter" id="{group['id']}"><div class="chapter-head"><p class="eyebrow">Bloque {len(chapters)+1:02d}</p><h2>{html.escape(group['title'])}</h2><p class="source-links">{' · '.join(refs)}</p></div><div class="points">{''.join(cards)}</div></section>''')

page = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Guía integral del segundo parcial · Historia de la Filosofía Antigua</title>
<style>
:root{{--bg:#f5f2ea;--paper:#fffdf9;--ink:#232b34;--muted:#536271;--line:#d7d3ca;--accent:#1c586b;--accent2:#a76734;--wash:#e6eff0;--shadow:0 8px 28px #29343b12}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.62 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}}a{{color:var(--accent)}}a:hover{{text-decoration-thickness:2px}}.shell{{display:grid;grid-template-columns:275px minmax(0,1fr);max-width:1480px;margin:auto;min-height:100vh}}aside{{background:#173c49;color:#e9f2f0;padding:28px 20px;height:100vh;position:sticky;top:0;overflow:auto}}aside h2{{font-size:.75rem;letter-spacing:.16em;text-transform:uppercase;color:#b8d6d7;margin:0 0 15px}}aside a{{display:block;padding:8px 9px;border-radius:8px;color:#f2f7f4;text-decoration:none;font-size:.91rem;line-height:1.3}}aside a:hover,aside a:focus{{background:#ffffff22}}aside .top{{font-weight:700;font-size:1.1rem;letter-spacing:-.02em;margin-bottom:28px}}main{{min-width:0;padding:36px clamp(20px,4vw,66px) 100px}}.hero{{background:linear-gradient(135deg,#173c49,#286979);color:white;border-radius:20px;padding:clamp(25px,4vw,52px);box-shadow:var(--shadow)}}.eyebrow{{text-transform:uppercase;letter-spacing:.14em;font-size:.72rem;font-weight:750;margin:0 0 10px}}h1{{font-size:clamp(2rem,4vw,3.5rem);line-height:1.08;margin:0 0 16px;max-width:800px;letter-spacing:-.035em}}.hero p{{max-width:790px;margin:0 0 13px;color:#e3f0ef}}.hero .meta{{margin-top:24px;font-size:.9rem;color:#bfe1df}}.toolbar{{position:sticky;top:0;z-index:2;background:#f5f2eaf2;backdrop-filter:blur(12px);padding:14px 0;display:flex;gap:10px;align-items:center;border-bottom:1px solid var(--line)}}.toolbar input{{width:min(100%,560px);border:1px solid #bac8c8;border-radius:10px;background:white;padding:11px 14px;font:inherit;color:var(--ink)}}.toolbar output{{color:var(--muted);font-size:.88rem;white-space:nowrap}}.chapter{{scroll-margin-top:85px;margin-top:50px}}.chapter-head{{border-bottom:2px solid var(--accent);padding-bottom:15px;margin-bottom:18px}}.chapter-head .eyebrow{{color:var(--accent2)}}h2{{font-size:clamp(1.5rem,2.5vw,2.1rem);line-height:1.2;letter-spacing:-.025em;margin:0 0 10px}}.source-links{{margin:0;font-size:.87rem;color:var(--muted)}}.points{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,370px),1fr));gap:13px}}.point{{scroll-margin-top:85px;background:var(--paper);border:1px solid var(--line);border-radius:13px;padding:20px 22px;box-shadow:0 2px 10px #29343b08}}.point:focus{{outline:2px solid var(--accent);outline-offset:3px}}h3{{font-size:1.08rem;line-height:1.35;margin:0 0 10px;color:#123c4b}}.number{{display:inline-block;font-size:.68rem;letter-spacing:.07em;background:var(--wash);color:var(--accent);padding:3px 6px;border-radius:5px;vertical-align:2px;margin-right:5px}}.point p{{margin:0 0 12px}}.point .locus{{font-size:.83rem;line-height:1.45;color:var(--muted);padding-top:12px;border-top:1px solid var(--line);margin:0}}.point .locus strong{{color:#80512f}}.note{{background:#fff9e9;border-left:4px solid #c2843d;padding:16px 20px;border-radius:8px;margin:22px 0;color:#4c4336}}.empty{{display:none;padding:45px 10px;text-align:center;color:var(--muted)}}footer{{font-size:.85rem;color:var(--muted);margin-top:55px;border-top:1px solid var(--line);padding-top:22px}}@media(max-width:900px){{.shell{{display:block}}aside{{position:relative;height:auto;max-height:230px}}aside .top{{margin-bottom:12px}}aside nav{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr))}}main{{padding-top:18px}}}}@media print{{aside,.toolbar{{display:none}}.shell{{display:block}}main{{padding:0}}.hero{{color:black;background:white;box-shadow:none;border-bottom:2px solid black}}.hero p,.hero .meta{{color:black}}.point{{break-inside:avoid;box-shadow:none}}.chapter{{break-before:page}}}}
</style></head><body><div class="shell"><aside><div class="top">HFA · 2.º parcial</div><h2>Índice de temas</h2><nav aria-label="Bloques de la guía">{nav}</nav></aside><main><header class="hero"><p class="eyebrow">Recurso de repaso · 12001</p><h1>Guía integral del segundo parcial</h1><p>Todos los núcleos de las once fichas del parcial, explicados en unidades breves y vinculados con pasajes primarios de Platón y Aristóteles.</p><p>Recorrido recomendado: formular la idea con tus palabras, ubicar su locus y volver a la ficha cuando necesites el argumento completo. En Aristóteles, seguí la secuencia sentidos de ser → <em>Categorías</em> → <em>Metafísica</em> VII.</p><p class="meta">{len(GROUPS)} bloques · {count} puntos de repaso · fuentes primarias y fichas enlazadas</p></header><div class="note"><strong>Cómo leer las referencias.</strong> «Fuente primaria / locus» identifica la obra y el tramo del argumento. «Abrir selección» abre la selección primaria del curso y «ver ficha» abre su explicación docente. Algunos loci se explican en la ficha aunque el pasaje completo esté fuera de la selección. Las explicaciones son síntesis de las fichas y bibliografía del segundo parcial, no citas textuales.</div><div class="toolbar"><input id="search" type="search" placeholder="Buscar tema, concepto o pasaje…" aria-label="Buscar en la guía"><output id="result">{count} puntos</output></div><div id="empty" class="empty">No hay puntos con ese término. Probá otra palabra o quitá el filtro.</div>{''.join(chapters)}<footer>Elaborado a partir de las fichas de clase y de las selecciones primarias incluidas en las lecturas del segundo parcial. La indicación de pasajes permite cotejar cada afirmación con su texto.</footer></main></div>
<script>
const input=document.getElementById('search'),output=document.getElementById('result'),empty=document.getElementById('empty');
const cards=[...document.querySelectorAll('.point')],sections=[...document.querySelectorAll('.chapter')];
input.addEventListener('input',()=>{{const q=input.value.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().trim();let visible=0;for(const card of cards){{const hay=card.textContent.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();card.hidden=!!q&&!hay.includes(q);if(!card.hidden)visible++;}}for(const section of sections)section.hidden=![...section.querySelectorAll('.point')].some(x=>!x.hidden);output.textContent=visible+' de '+cards.length+' puntos';empty.style.display=visible?'none':'block';}});
</script></body></html>'''

OUT.write_text(page, encoding="utf-8")
print(f"Wrote {OUT.relative_to(ROOT)}: {len(GROUPS)} blocks, {count} points, {len(page)} characters")

