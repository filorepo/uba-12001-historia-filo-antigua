# Incorporación — Símiles del sol y la línea dividida (21/09/2026)

## Alcance y fuente

Origen: `/Users/jcancela/Downloads/21-09-historia`. El aviso de Lucas Soares identifica como lectura obligatoria la ficha de la clase del lunes 21/09, 14–18 h, y la bibliografía de Vallejo Campos. La ficha prescribe explícitamente Vallejo Campos, *Adonde nos lleve el logos. Para leer la República de Platón*, pp. 182–202, secciones «La analogía del bien con el sol» y «La línea dividida y la dialéctica», junto con los textos 13, 14 y 16 de la selección primaria de Platón. Todos se vinculan al segundo parcial.

| Original recibido | Copia incorporada | Resultado |
| --- | --- | --- |
| `FICHA Símiles del sol y la línea dividida_2c.2026.pdf` | [PDF](../../bibliografia/teorico/unidad_4/ficha_de_clase_similes_del_sol_y_la_linea_dividida_2c_2026.pdf) · [MD](../../bibliografia/teorico/unidad_4/ficha_de_clase_similes_del_sol_y_la_linea_dividida_2c_2026.md) | 31 páginas; una ficha de la clase completa |
| `Vallejo Campos_Sol y línea dividida.pdf` | [PDF](../../bibliografia/teorico/unidad_4/vallejo_campos_sol_y_linea_dividida.pdf) · [MD](../../bibliografia/teorico/unidad_4/vallejo_campos_sol_y_linea_dividida.md) | 11 hojas, con páginas impresas 182–202, dos por hoja salvo la última |
| `Grube - El pensamiento de Platón_cap 1.pdf` | [copia existente](../../bibliografia/teorico/unidad_4/grube_el_pensamiento_de_platon_cap_1.pdf) · [MD](../../bibliografia/teorico/unidad_4/grube_el_pensamiento_de_platon_cap_1.md) | SHA-256 idéntico (`17cfc6694423e607ea96aa88b391e82daa09cb9fe1caefb3c3470219d1ee3217`); ya asignado al segundo parcial desde el 14/09; no se duplicó |

## Conversión y control

La ficha se convirtió con `sk ocr --disable-ocr`, aprovechando su capa digital. Tiene 31 marcadores de página. Se cotejaron la portada y las páginas del gráfico sol–Bien, la línea dividida y el cierre bibliográfico. `sk` conservó como imágenes los diagramas de las páginas 19 y 24. La tabla compleja de la página 10 quedó desordenada en Markdown; se sustituyó por un recorte legible del gráfico original y una lectura textual de sus tres momentos. No se inventó un esquema nuevo.

Vallejo Campos tiene una capa de texto incompleta y corrupta: la extracción rápida de `sk` dejó gran parte de las hojas vacías. Se intentó `sk ocr --force-ocr --mode balanced --use-llm`, pero la descarga/carga del modelo no avanzó; se interrumpió sin producir un resultado. La copia final usa OCR de Tesseract con el modelo español `tessdata_best`, a 300 dpi, sobre cada página impresa recortada por separado. Se respetó el orden izquierda–derecha, se conservan notas al pie y números impresos, y se quitaron los guiones de cortes de renglón. Tiene 11 marcadores para 11 hojas y páginas impresas 182–202; la mitad derecha de la última hoja está en blanco. Las muestras cotejadas con el PDF incluyen el comienzo, una hoja central sin capa de texto y el final. El texto es legible para búsqueda y estudio; las transliteraciones griegas, nombres propios y referencias de notas pueden contener errores OCR puntuales, por lo que el PDF sigue siendo la referencia para citas literales.

No existe audio de la clase del 21/09. Se creó un solo [registro de clase](../../cursada/teorico/2026-09-21/notas.md) con las fuentes, sin desgrabado ni reconstrucción de la exposición oral. Las dos nuevas lecturas están etiquetadas como `secundaria` y `segundo_parcial` en `.meta/content_tags.json`; Grube ya tenía esas etiquetas. No se modificó el progreso personal de lectura ni se creó un manifiesto que oculte otros materiales.
