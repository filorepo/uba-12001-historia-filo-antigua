# Cotejo de Drive: Aristóteles para el segundo parcial

Fecha: Lun 26/10/26. Fuente: [carpeta Aristóteles de HFA2026](https://drive.google.com/drive/folders/1tZfq8XpUx3su9z1i5Ig6YQGMkAuTTlYG). El cotejo abarca los 11 PDFs de esa carpeta: ocho ya tenían copia y etiqueta en el repositorio; se incorporaron los tres restantes. Este resultado describe la cobertura de esa carpeta, sin afirmar que cubra toda la bibliografía del programa.

## Archivos incorporados

| Nombre en Drive | Copia original y OCR | Alcance confirmado |
| --- | --- | --- |
| `5. FICHA DE CLASE Ousía en Metafísica.pdf` | [PDF](../../bibliografia/teorico/unidad_5/FICHA_de_clase_ousia_en_metafisica.pdf) · [MD](../../bibliografia/teorico/unidad_5/FICHA_de_clase_ousia_en_metafisica.md) | Ficha completa de María Elena Díaz, 16 páginas; clase del jueves 22/10; prescribe los textos 17–21 y Vigo, pp. 149–164. |
| `5.0. Bibliografía sobre Ousía en Metafísica (Vigo).pdf` | [PDF](../../bibliografia/teorico/unidad_5/bibliografia_sobre_ousia_en_metafisica_vigo.pdf) · [MD](../../bibliografia/teorico/unidad_5/bibliografia_sobre_ousia_en_metafisica_vigo.md) | Portada y pp. impresas 149–164 de *Aristóteles. Una introducción*, de Alejandro G. Vigo; no incluye el resto del libro. |
| `Selección de textos aristotélicos 2.2026.pdf` | [PDF](../../bibliografia/teorico/unidad_5/seleccion_de_textos_aristotelicos_2_2026.pdf) · [MD](../../bibliografia/teorico/unidad_5/seleccion_de_textos_aristotelicos_2_2026.md) | Antología de 32 páginas; fichas del 19 y 22/10: textos 15, 17–21 y 27–30. |

## Paginación y control del OCR

Se conservaron los tres PDF recibidos y se generaron los MD homónimos con `sk ocr --target md`; el escaneo de Vigo requirió `--force-ocr`. Los MD tienen respectivamente 16, 17 y 32 marcadores de página, iguales a las páginas de sus PDF. Se cotejaron comienzo, tramo medio y final de cada copia; en Vigo se revisaron también páginas impresas 149, 156, 163 y 164. La ficha mostró un párrafo fuera de orden en la primera página: se reubicó contra el PDF, se restituyeron cabecera y rótulo de bibliografía secundaria, y se separó el texto de licencia que el OCR intercaló en párrafos. En la selección se corrigieron dos falsas llamadas a nota procedentes del número de línea 20 y de la conjunción «o».

El OCR de Vigo omitió las notas 166, 168 y 186 y leyó la llamada 167 como 67. Se restituyeron las tres notas desde las páginas escaneadas y se corrigió la llamada. El MD final contiene las llamadas `<sup>166</sup>`–`<sup>188</sup>` y los 23 cuerpos delimitados con `FOOTNOTE START/END`.

## Etiquetas del viewer

La selección se marcó como fuente primaria para el segundo parcial en las páginas OCR 13, 15–19 y 24–28. Esas páginas incluyen los textos indicados por las fichas; la página 24 conserva también el final del texto 26 antes del comienzo del 27 porque el viewer recorta por página. La ficha y Vigo se marcaron como bibliografía secundaria obligatoria y segundo parcial; Vigo está completo solo respecto del extracto recibido, pp. 149–164. Se conservaron los estados personales de lectura.

La consulta a `/api/content-tag-view?repo=12001&tag=segundo_parcial` devolvió 40 fragmentos y mostró los tres nuevos documentos con títulos legibles y los rangos previstos. [Índice de la unidad 5](../../bibliografia/teorico/unidad_5/README.md).

## Límite previo del lote

El PDF de Reale sobre *Categorías* incorporado antes de este cotejo conserva la omisión del marcador 2/15 registrada en el [informe anterior](2026-10-22-ousia-en-categorias.md); la presente incorporación no completa esa página.
