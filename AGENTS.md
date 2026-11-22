# AGENTS.md — Historia de la Filosofía Antigua (12001)

**Notas al pie: regla obligatoria para todo Markdown generado o regenerado:** delimitar cada nota completa y sus continuaciones con las marcas `FOOTNOTE START/END` del [contrato compartido](../uba-filo-base/docs/agent-contratos/notas-al-pie.md). Aplicar también al revisar la salida de `sk ocr`, conservar paginación y texto visible, y cotejar límites con el original. Las llamadas a notas deben escribirse siempre como `<sup>…</sup>`, incluso dentro de una oración; delimitar además el cuerpo completo. Esto también rige para generación directa fuera de `sk`.

Instrucciones mínimas para agentes que operan en este repositorio.

**Todo Markdown futuro:** al generar o regenerar cualquier archivo `.md`, aplicar el [contrato de encabezados para el índice Zen](../uba-filo-base/docs/agent-contratos/markdown-indice-zen.md). El resultado debe contener encabezados ATX reales (`#` a `####`) que describan sus partes; en documentos extensos, usar secciones `##` y subsecciones cuando correspondan. No hace falta adaptar los Markdown existentes salvo pedido expreso. Obligatorio también: una línea física por párrafo de prosa y unión de palabras partidas por maquetación, conservando guiones léxicos y los saltos estructurales de listas, tablas, versos, código y fórmulas.

**Viewer compartido y autores:** para actualizar funciones, estilos, audio, prompts o fichas globales, leer [AGENTS troncal](../uba-filo-base/AGENTS.md#mantenimiento-de-las-funciones-del-viewer) y [mantenimiento vigente](../uba-filo-base/docs/agent-contratos/mantenimiento-viewer.md). Las fichas se agregan/actualizan en `uba-filo-base/carrera/autores/` siguiendo [el procedimiento](../uba-filo-base/carrera/autores/README.md#agregar-o-actualizar-una-ficha), con revisión, respaldo y fuentes; no duplicarlas en libros ni en esta materia. Conservar el comportamiento vigente de audio, búsqueda y UX; los planes de incrementos son antecedentes históricos.

**Enriquecer un artículo o libro MD:** seguir [`../uba-filo-base/docs/agent-contratos/enriquecer-fuente.md`](../uba-filo-base/docs/agent-contratos/enriquecer-fuente.md). «Enriquecer» incluye OCR cotejado, resaltados pertinentes, comentarios Markdown estructurados y desarrollados (resumen en el título, tablas/esquemas e imágenes verificadas cuando ayuden) y conceptos breves anclados a uno–cinco párrafos; guardar en `.meta/` y verificar en el viewer.

**Listas de lectura por parcial:** seguir [contrato de lecturas](../uba-filo-base/docs/agent-contratos/lecturas-parcial.md) y el prompt compartido `uba-filo-base/prompts/READING_LIST_PROMPT.md`. Catálogo en `examenes/<instancia>/lecturas.json`; estados/criticidad personales en `.meta/reading_progress.json`. Preservar rangos, grupos, faltantes y progreso; no inferir aprendizaje ni alcance. Bookmarks: tecla `'`, quitar en HOME/popup sin borrar documentos.

**Títulos de los materiales en vistas de parcial:** al etiquetar un documento en `.meta/content_tags.json`, asignar `title` legible al assignment del examen. Para fichas de clase usar `FICHA: DD/MM/AAAA - Descripción` con la fecha real de la clase. Para papers, artículos y recortes de autor usar `Título del texto - Nombre del autor`, respetando el título y la firma de la fuente, no el nombre del archivo. Para presentaciones, apuntes, guías y selecciones usar un título descriptivo con el tipo de material; no atribuirles un autor inexistente. Conservar rutas, rangos OCR y estados personales. Verificar los títulos en `/api/content-tag-view` después de incorporarlos.

- **Formato visible de fechas:** toda columna Markdown de fecha —encabezada `Fecha`, `Fecha ...`, `Inicio` o equivalente— usa exclusivamente `DDD DD/MM/AA` en español (por ejemplo, `Jue 08/10/26`), sin horarios anexos; los rangos llevan el día de la semana en ambos extremos. Excepciones técnicas: `cursada/README.md` y `examenes/fechas.md` conservan ISO `YYYY-MM-DD` porque el viewer los parsea.

## Qué es este repo

Repositorio personal de cursada de **Historia de la Filosofía Antigua** (FI UBA, código 12001). Espacio de trabajo del estudiante; no reemplaza el campus ni el programa oficial.

## Antes de editar

1. Leer `README.md` (datos, comisiones). Cronograma → [`CRONOGRAMA.md`](CRONOGRAMA.md). TPs → [`tps/README.md`](tps/README.md). Calificaciones → [`CALIFICACIONES.md`](CALIFICACIONES.md). Bibliografía → [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md).
2. Si el usuario pregunta **qué hay que hacer**, **qué está pendiente** o el estado de tareas de la materia: leer y actualizar [`TODO.md`](TODO.md).
3. Usar `administracion/programa/programa_2026.pdf` como fuente de verdad del programa y la bibliografía oficial (2ºc 2026). El archivo `programa_2024.pdf` es solo referencia histórica (2ºc 2024).
4. No inventar fechas de parciales/finales, requisitos de regularidad ni comisiones: si no está documentado, marcar `TBD` en [`examenes/fechas.md`](examenes/fechas.md) (y el volcado humano en `CRONOGRAMA.md`).
5. Teórico y teórico-práctico son de asistencia optativa; prácticos son obligatorios (75%).

## Dónde va cada cosa

| Tipo de archivo | Carpeta |
| --- | --- |
| Pendientes / TODO de la materia | [`TODO.md`](TODO.md) — `[ ]` por hacer · `[/]` en progreso · `[x]` completo (badge viewer = en progreso) |
| Datos / evaluación / comisiones | [`README.md`](README.md) |
| Horario, fechas, clases (teórico / TP / práctico) | [`CRONOGRAMA.md`](CRONOGRAMA.md) |
| Listado bibliográfico del programa | [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md) |
| Programa oficial | `administracion/programa/` |
| Inscripción / trámites | `administracion/inscripcion/` |
| Fichas organizacionales (p. ej. presentación) | `administracion/` (presentación: `ficha_presentacion_materia_2c2026.pdf`; no en `bibliografia/`) |
| Cronograma práctico com. 3 (Macías) | `administracion/cronograma_practicos_macias_hfa_2026.pdf` |
| Notas / desgrabado / lecture de una clase | `cursada/<tipo>/<YYYY-MM-DD>/<tipo>_<tema>.{md,txt,mp4,vtt}` + `notas.md` corto |
| Índice de clases | [`cursada/README.md`](cursada/README.md) · índice fuente; no es un atajo independiente en FILOstudio |
| Prompt de enriquecimiento (`sk transcribe`) | `prompts/TRANSCRIPT_PROMPT.md` |
| Prompt de resumen (`sk summary`) | `prompts/SUMMARY_PROMPT.md` |
| Prompt de QA de subtítulos | `uba-filo-base/prompts/LECTURE_SUBTITLES_QA_PROMPT.md` (compartido por todas las materias) |
| Prompts de generación del viewer (6 ítems) | [`prompts/viewer_generate.json`](prompts/viewer_generate.json) |
| Prompt de conceptos masivos del viewer | [`prompts/viewer_concepts.json`](prompts/viewer_concepts.json) · contrato `uba-filo-base/docs/agent-contratos/viewer-concepts.md` |
| Preguntas de estudio / niveles / rúbrica | [`prompts/study_questions.json`](prompts/study_questions.json) · contrato `uba-filo-base/docs/agent-contratos/study-progress.md` |
| Preguntas y respuestas de Super Guía | [`prompts/super_guia.json`](prompts/super_guia.json) · output [`super_guia/README.md`](super_guia/README.md) · contrato `uba-filo-base/docs/agent-contratos/super-guia.md` |
| PDFs de campus / bibliografía del programa | `bibliografia/` |
| Pack práctico Macías (fuente / secundaria / guías) | `bibliografia/practica/{primario,secundario,complementario}/` |
| Exámenes de ejemplo | `examenes/<instancia>/<stem>.{pdf,md}` (p. ej. `primer_parcial/`) · contrato `uba-filo-base/docs/agent-contratos/examenes-ejemplo.md` |
| Fechas de evaluación (parseable) | [`examenes/fechas.md`](examenes/fechas.md) |
| Resúmenes (raíz estándar) | `resumenes/` |
| Resúmenes por libro/ficha | `resumenes/<nombre_archivo_libro_snake>/` |
| TPs | [`tps/`](tps/) · índice [`tps/README.md`](tps/README.md) |
| Entrega de TP | `tps/<nn>_<slug>/entrega.md` o `consigna_NN.md` (copia de la plantilla) |
| Calificaciones | [`CALIFICACIONES.md`](CALIFICACIONES.md) |
| Anotaciones del viewer (highlight / comentario / concepto) | `.meta/<ruta-del-md>.json` (espejo desde la raíz; no modifica el archivo) |

## Bibliografía en el repo

- **Cotejo del Campus:** seguir [`prompts/CAMPUS_BIBLIOGRAFIA_PROMPT.md`](prompts/CAMPUS_BIBLIOGRAFIA_PROMPT.md). Inventariar cada recurso de la sección solicitada con URL, copia original, MD y alcance. La ubicación en «bibliografía secundaria obligatoria» y las indicaciones de cátedra pueden actualizar la clasificación complementaria del programa: registrar la evidencia, sin extender un extracto al libro entero. Cada PDF incorporado o encontrado sin digitalización debe tener MD homónimo; verificar páginas, cabeceras, notas y fin del documento. Conservar originales y anotaciones. Completar kind + parcial para los materiales del alcance confirmado por el usuario, sin modificar fechas ni planes confirmados. Actualizar índices, README, notas/ficha de la clase e informe de cotejo, y entregar links directos. No afirmar que todo el programa está cubierto por haber cotejado una pestaña; distinguir cobertura del Campus de faltantes de páginas en sus propias copias.

- Layout **target**: `bibliografia/{practica,teorico,teorico-practico}/` (teórico por `unidad_N/` según programa). Índice: `bibliografia/README.md`.
- Pack del práctico Macías: `bibliografia/practica/primario|secundario|complementario/` (índice: `bibliografia/practica/README.md`).
- Teórico: `bibliografia/teorico/unidad_N/`. Teórico-práctico (p.ej. Fuentes 6/8, Heráclito I 10/8, Heráclito II 13/8): `bibliografia/teorico-practico/`. Packs de Campus (“Selecciones de textos, Fichas de clase y Bibliografía obligatoria”) van ahí, no en `cursada/`.
- Nombres: `snake_case` derivado del **nombre original del archivo** (respetar el rótulo del campus; no inventar títulos a partir del contenido). Quitar ruido de descarga tipo `(1)`.
- No dejar PDFs de campus fuera de `bibliografia/` (no hay `cursada/.../material/`).
- No mezclar fichas históricas de programas anteriores en `bibliografia/`.
- **`bibliografia/` = fuentes originales** (PDFs/libros/fichas de cátedra; si el campus entrega PPT/EPUB, se guarda el formato original).
- Excepción: **`sk ocr`** deja un `.md` **al lado del PDF**, mismo stem (`libro.pdf` → `libro.md`). Imágenes extraídas: `.assets/<stem>/` (el viewer no lista `.assets`). Es la digitalización de la fuente, no un resumen.
- **Nunca** guardar ahí `sk say` / `sk summary` / `sk lecture` (`.mp3`, `.say.txt`, resúmenes, `.mp4`): van en `resumenes/<stem_fuente>/`.
- Al linkear una fuente con OCR: siempre **PDF + MD**. El MD lleva a la izquierda el icono AI (`<a class="ocr-md">` + `assets/ai-sparkle.svg`).

## Resúmenes de bibliografía

- Carpeta raíz **siempre** `resumenes/` (todas las materias).
- Estructura: `resumenes/<nombre_archivo_libro>/archivo.md`
- Perfil: **`filosofia`**. Contrato: `uba-filo-base/docs/agent-contratos/resumenes-bib.md` · plantilla `templates/TEMPLATE_RESUMEN_BIB_FILO.md` (no el molde de Lógica).
- Preferir PDFs de `bibliografia/`. Skill: `uba-filo-resumen-bib` (elige perfil por materia).
- CLI preferida: `sk summary PATH` (OpenAI vía sk). Prompt: [`prompts/SUMMARY_PROMPT.md`](prompts/SUMMARY_PROMPT.md) + `--instruction`. Salida default: `resumenes/<stem>/<slug>.md`. Skill: `sk-summary`.
- Formato: cabecera `##` + Fuente/Cursada (**sin YAML**); tesis en prosa continua **por secciones del PDF** (modelo: `resumenes/bravo_f_2004_…/resumen.md`); loci en el mismo resumen; tablas solo si conceptualizan; Commons/`assets/` si aportan (sin mermaid).
- Artefactos generados del mismo libro (audio `sk say`, video `sk lecture`, guiones `.say.txt`, etc.) también viven bajo `resumenes/<stem>/`, no en `bibliografia/` (salvo el OCR, que va al lado del PDF).

## OCR de fuentes (`sk ocr`)

- **Conversión obligatoria al incorporar PDF:** el `.md` homónimo debe producirse con `sk ocr PATH --target md` (usar `--force-ocr` cuando la capa textual sea defectuosa). No fabricar el MD con `pdftotext`, extracción plana, una imagen por página ni una síntesis: eso no sustituye la conversión estructurada. Conservar el PDF original. Si `sk ocr` falla, dejar el caso pendiente y no presentar el MD como digitalización terminada. Auditar con la misma regla los PDF de un lote antes de darlo por completo.

- Para nuevas fichas y extractos, aplicar también los controles de [`prompts/CAMPUS_BIBLIOGRAFIA_PROMPT.md`](prompts/CAMPUS_BIBLIOGRAFIA_PROMPT.md): bloques sucesivos de una misma clase, alcance por páginas impresas, calidad de la capa textual, orden de notas en columnas y diagramas. En fichas de clase docentes no comprobar licencias ni agregar encabezados editoriales de atribución/licencia al Markdown. Caso de referencia: [`14/09/2026 — Platón`](administracion/auditorias/2026-09-18-platon.md).

- Ejecutar los trabajos `--force-ocr` **en serie**: el backend local Surya/llama puede compartirse entre procesos y cerrarse al terminar uno, interrumpiendo otro. No aceptar salidas con errores de conexión; repetir el documento afectado de forma aislada. Verificar cantidad de marcadores de página, orden en escaneos dobles y comienzo/centro/final contra el PDF; corregir sólo errores comprobables. Escapar signos `<…>` literales para que no desaparezcan como HTML en el viewer.

- CLI: `sk ocr PATH --target md --force-ocr` (repo `~/Documents/personal/sk`). Skill: `sk-ocr`.
- Salida de un PDF en `bibliografia/`: **mismo stem, mismo directorio** (`platon_menon_laques_losada.pdf` → `platon_menon_laques_losada.md`). Imágenes: `.assets/<stem>/` al lado (ocultas en el viewer).
- Al citar esa fuente: `[PDF](stem.pdf)` + `<a class="ocr-md" href="stem.md"><img src="assets/ai-sparkle.svg" alt="" width="14" height="14"> MD</a>`.

## Desgrabaciones (`sk transcribe`)

- CLI: `sk transcribe` (repo `~/Documents/personal/sk`).
- Prompt: [`prompts/TRANSCRIPT_PROMPT.md`](prompts/TRANSCRIPT_PROMPT.md).
- Estructura del apunte = la del prompt (no hay `TEMPLATE_CLASE.md`).
- Naming: `<tipo>_<tema>.{txt,md,mp4,vtt}` (la fecha va en la carpeta).
- Por clase: `cursada/<tipo>/<YYYY-MM-DD>/` (`.txt` crudo, `.md` apunte, `.mp4` lecture y `.vtt` homónimo de subtítulos).
- Skill: `sk-transcribe` / `sk-lecture`.
- **Grabaciones en partes:** si pertenecen a la misma fecha/tipo, son una única clase. Unir en orden antes de transcribir, conservar originales y verificar duración; generar un audio canónico y un único conjunto de artefactos. Registrar partes/duraciones en `notas.md` e indexar sólo el audio unido. Seguir el contrato compartido de apuntes, sección «Grabaciones cortadas».
- **Estándar persistente de clase:** el `.md` (también llamado “resumen de clase”) debe ser una **desgrabación limpia, exhaustiva y fiel**: conserva el desarrollo conceptual, las explicaciones, ejemplos, objeciones y advertencias de la docente; elimina sólo baches, silencios, muletillas y contenido ajeno. No reducirlo a una síntesis breve.
- **Lectures:** generar desde el `.md` final —no desde una síntesis independiente— una lecture de **30 a 35 minutos efectivos** (guion de 4.200–5.200 palabras). Debe seguir la arquitectura y el contenido del apunte, explicitar transiciones y no introducir información ajena. Cada `.mp4` debe quedar acompañado por su `.vtt` homónimo; `sk lecture` lo genera por defecto y el viewer lo carga automáticamente. La tarea no se considera completa hasta superar el gate técnico y el QA lingüístico de `uba-filo-base/docs/agent-contratos/apuntes-clase.md`, usando `uba-filo-base/prompts/LECTURE_SUBTITLES_QA_PROMPT.md`; revisar especialmente nombres, obras, loci y términos griegos sin tocar timestamps. Ver `prompts/LECTURE_PROMPT.md`.

## Convenciones

- Artefactos de clase **solo** en `cursada/<teorico|practico|teorico-practico>/<YYYY-MM-DD>/…`. Preferir `sk transcribe` / `sk lecture`. Contrato: `uba-filo-base/docs/agent-contratos/apuntes-clase.md`.
- [`cursada/README.md`](cursada/README.md) es **solo el índice** (tablas Por fecha / Por tipo). No explicar el scaffold ahí. Convención:

```text
cursada/<tipo>/<YYYY-MM-DD>/
  <tipo>_<tema>.{txt,md,mp4,vtt}
  notas.md          # suplemento corto: se crea junto con el apunte
  .gitkeep          # si la fecha todavía no tiene material
```

`notas.md` no se crea vacío. Plantilla: `uba-filo-base/templates/TEMPLATE_NOTAS_CLASE.md`. Al agregar una clase: fila en Por fecha y en la tabla del tipo. Carpetas de fecha para todo el cuatrimestre; índice y viewer solo listan las que tienen contenido.
- Al crear un apunte de clase: **siempre** `notas.md` corto (de qué se trató + two-liners + links + espacio libre; cabecera con **ficha** o `TBD`) **y** fila en [`cursada/README.md`](cursada/README.md) (**Por fecha** y **Por tipo**). La columna se llama **Contenido**; las fechas fuente siguen en `YYYY-MM-DD`; los recursos se separan con ` · `. Para clases nuevas, indexar un único `[audio](...)` ya unido. La sintaxis `audio [p1](...parte1.m4a) · [p2](...parte2.m4a)` se conserva únicamente para registros legacy. Toda clase teórica o teórico-práctica debe incluir allí su `[ficha Tema](...md)` cuando exista, sin anteponer “obligatoria” (es implícito para las fichas). No agregar iconos manuales: el viewer los deriva del tipo/extensión y muestra fecha `DD/MM/AA`, lista por recurso y subítems de audio legacy. Si [`CRONOGRAMA.md`](CRONOGRAMA.md) tiene fila de esa fecha, linkear el apunte. No esperar “actualizá refs / README”.
- **No** crear `notas.md` vacío. Si la fecha no tiene contenido, dejar la carpeta (`.gitkeep` si hace falta); el viewer no muestra carpetas vacías.
- **No** usar `notas.md` como segundo apunte ni como resumen-bib; no reescribir notas legacy largas salvo pedido.
- En apuntes: **tablas** para mapas/relaciones; **no Mermaid** (Cursor preview no lo renderiza). Ver `prompts/TRANSCRIPT_PROMPT.md`.
- En resúmenes-bib: imagen pedagógica en `resumenes/<stem>/assets/` (o Commons) cuando aporte; ver `resumenes-bib.md`.
- Al agregar o renombrar PDFs en `bibliografia/`, actualizar `bibliografia/README.md` y los links de [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md).
- Al cambiar cronogramas PDF: actualizar [`CRONOGRAMA.md`](CRONOGRAMA.md).
- En bibliografía, distinguir: **fuentes de lectura obligatoria** vs **bibliografía secundaria de lectura obligatoria** (y, si aparece, complementaria/general).
- Links **(externo)**: `bibliografia/{practica,teorico,teorico-practico}/externos/<autor>/` (MD + `.assets/<stem>/`). No usar paths absolutos `/Users/…`.
- La bibliografía del programa puede cambiar durante la cursada: no tratar el listado de `BIBLIOGRAFIA.md` como inmutable sin contrastar con cátedra/campus.
- Preferir editar Markdown existente antes de crear archivos nuevos en la raíz.
- **Trabajos prácticos (entrega).** Plantilla canónica: `uba-filo-base/templates/TEMPLATE_TP.md`. Override local, si hace falta: `templates/TEMPLATE_TP.md` (este repo). Al **agregar un TP**: copiar la plantilla vigente a `tps/<nn>_<slug>/entrega.md` (o `consigna_NN.md` si hay varias entregas); completar carátula (DNI 30926897); **sin links a archivos del repo** (el MD se exporta a PDF); no redactar «Respuestas» salvo pedido; linkear esa copia en [`tps/README.md`](tps/README.md) **y** en `tps/<nn>_<slug>/README.md`. En la columna `Path` del índice, mostrar la ruta `tps/...` como enlace Markdown al archivo (el destino es relativo a `tps/README.md`).
- **Anotaciones del viewer:** resaltado, comentario y concepto de un `.md` viven en `.meta/<ruta-relativa>.json` (p. ej. `bibliografia/practica/secundario/foo.md` → `.meta/bibliografia/practica/secundario/foo.md.json`). Para conceptualizar todos sus párrafos, ejecutar desde `uba-filo-base` primero `python3 viewer/concepts.py --repo-root ../uba-12001-historia-filo-antigua --dry-run <ruta.md>` y luego sin `--dry-run`; el criterio disciplinar se edita en [`prompts/viewer_concepts.json`](prompts/viewer_concepts.json). No usar `--replace` salvo pedido. Contrato: `uba-filo-base/docs/agent-contratos/viewer-concepts.md`. No marcar el Markdown fuente; no borrar `.meta/` sin pedido.
- **Generar (viewer):** al seleccionar texto, el spark abre **6** prompts de [`prompts/viewer_generate.json`](prompts/viewer_generate.json), incluido «Explicación extendida» (título + prompt + selección + documento abierto → OpenAI → nota sin encabezados; no se guarda en el repo salvo «Agregar como comentario»). Contrato: `uba-filo-base/docs/agent-contratos/viewer-generate.md`. Atajo **RESÚMENES** del menú → [`resumenes/README.md`](resumenes/README.md). En FILOstudio con Historia JSON v2, **Cursada** abre la sección integrada (antes «Fechas») en `#/12001/CRONOGRAMA.md`. `#/12001/__cursada__` es solo un alias de compatibilidad; no reintroducir un acceso separado. El índice fuente [`cursada/README.md`](cursada/README.md) conserva su función y convenciones.
- **Menú del viewer:** una sola lista de atajos (sin bloque de carpetas): HOME, PROGRESO, SUPER GUÍA, TODO, README, CRONOGRAMA, CURSADA, TPs, RESÚMENES, EXAMENES, BIBLIOGRAFIA, ADMINISTRACION, PROMPTS, ARCHIVOS (árbol; colapsado por default). Esta materia no tiene **EJERCICIOS**.
- **Práctica / simulador de examen:** botón 🧠 o atajo `\`; el programa más reciente delimita los temas y puede sumarse un archivo/libro y un enfoque. Los Markdown de exámenes reales se incluyen automáticamente para calibrar forma y dificultad. `default_complexity` debe representar el **Nivel parcial**. La corrección se calibra a un parcial presencial manuscrito: respuesta ideal y puntos son orientativos, no un checklist exhaustivo; notas altas deben ser alcanzables sin exigir aparato crítico no pedido. En oral no penalizar dicción, reiteraciones ni disfluencias comprensibles. Cada examen nuevo obliga a contrastar y, si aporta evidencia, ajustar niveles, consigna docente y rúbrica en [`prompts/study_questions.json`](prompts/study_questions.json), sin copiar preguntas. Historial en `.meta/study_progress.json` y dashboard **PROGRESO**. No borrar el historial ni exponer la respuesta ideal antes de evaluar. Contrato: `uba-filo-base/docs/agent-contratos/study-progress.md`.
- **Packs de examen (viewer):** etiquetas en [`.meta/content_tags.json`](.meta/content_tags.json). Kind: `primaria` / `secundaria` / `optativa`. Examen: `primer_parcial` / `segundo_parcial` (`examen` = prefijo de `CALIFICACIONES.md`). Multi-tag = varios assignments al mismo path. No marcar el `.md` fuente. Contrato: `uba-filo-base/docs/agent-contratos/content-tags.md`. Si falta la copia → `TODO.md`.
- **Exámenes de ejemplo:** guardar fuente y transcripción con el mismo stem en `examenes/<primer_parcial|segundo_parcial|recuperatorio|final|otra_instancia>/`. Si llega una imagen, convertirla completa a PDF; transcribir con `uba-filo-base/prompts/EXAMPLE_EXAM_PROMPT.md`, sin resolver consignas. El viewer los descubre automáticamente y el MD admite comentarios. No registrar exámenes históricos en `examenes/fechas.md`.
- **Super Guía:** `super_guia/README.md` se genera desde los 14 núcleos temáticos del programa vigente, con ≥10 preguntas por núcleo. Los exámenes reales calibran la forma; las respuestas solo pueden usar `bibliografia/`, `resumenes/`, `cursada/` y `tps/`, con links y citas verificadas. Editar preguntas y respuestas por separado en [`prompts/super_guia.json`](prompts/super_guia.json), subir `version` y regenerar ante cambios sustantivos. Cada pregunta admite respuesta oral; la transcripción y el criterio especial de evaluación se configuran en `oral` de [`prompts/study_questions.json`](prompts/study_questions.json), se usa la misma rúbrica y se persiste en PROGRESO como Nivel parcial (`answer_mode: oral`, `origin: super_guia`), sin guardar audio. No penalizar artefactos plausibles del reconocimiento ni oralidad normal cuando el sentido se recupere; mantener el rigor sobre conceptos, atribuciones, argumentos y omisiones. Primero ejecutar `viewer/super_guide.py --dry-run`. Checkpoint técnico: `.meta/super_guia.json`. Contrato: `uba-filo-base/docs/agent-contratos/super-guia.md`.
- **Fichas de clase (viewer HOME):** SIEMPRE que se agregue una ficha de clase, sus archivos deben llevar el prefijo `FICHA_` en el nombre (PDF + OCR MD con el mismo stem) y vivir en `bibliografia/`. Listarla en [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md) como `- Ficha de clase: …`. El HOME (después de Exámenes) las arma solo y antepone `FICHA:` al título. Presentación de la materia: `administracion/` (no en `bibliografia/`). Al agregar una ficha: copiar, OCR, refs en `BIBLIOGRAFIA.md` + `bibliografia/README.md` + `notas.md` / cronograma.
- **EJERCICIOS (viewer):** sección opt-in. Allowlist: `EJERCICIOS_REPOS` en `uba-filo-base/viewer/static/app.js` (hoy: Lógica 12005). Esta materia **no** está en la lista: no crear `ejercicios/` ni agregar el atajo salvo pedido.

## Qué no hacer

- No borrar el programa ni PDFs de `bibliografia/` sin pedido explícito.
- No borrar `.meta/` (anotaciones del viewer) sin pedido explícito.
- No reintroducir carpetas legacy `cursada/**/material/`.
- No mezclar apuntes de Lógica o Fundamentos en este repo.
- No asumir que los PDFs en `bibliografia/` agotan la bibliografía del programa.

**Exámenes personales manuscritos:** seguir la sección de fotografías y manuscritos del [contrato compartido](../uba-filo-base/docs/agent-contratos/examenes-ejemplo.md) y [examenes/README.md](examenes/README.md). PDF único en orden indicado, imágenes originales sin pérdida y MD completo cotejado hoja por hoja; transcribir también respuestas existentes y correcciones docentes, sin corregir conceptualmente al estudiante.
