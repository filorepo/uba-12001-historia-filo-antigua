# Campus: materiales anunciados el 10 y 11/11/2026

## Fuentes y alcance

- Lucas Soares, anuncio del 10/11/2026: [foro](https://campus.filo.uba.ar/mod/forum/discuss.php?d=161987#p531479). Ficha del 05/11 (14–16 h) y bibliografía obligatoria Gómez-Lobo/Reale. Recursos Campus 787658, 787659, 787660.
- Gabriela Müller, anuncio del 11/11/2026: [foro](https://campus.filo.uba.ar/mod/forum/discuss.php?d=162007#p531510). Selección de Epicuro para el 12/11, recurso 787669.
- No se procesó el otro correo de Gabriela de las 09:18 ni se auditó todo el Campus.
- Inclusión en **segundo parcial** por pedido del estudiante; no supone una nueva indicación de alcance de la cátedra.

## Digitalización y QA

Los cuatro PDF originales se conservaron sin cambios. Conversión mediante `sk ocr --target md`, Marker 2.2.0 local en entorno Python 3.12 aislado. Ficha, Gómez-Lobo y Epicuro: `--disable-ocr`. Reale: se descartó la conversión de capa textual defectuosa y se repitió `--force-ocr --mode fast --force`. Sin API/LLM externo.

| Material | Páginas PDF/MD | Markdown | SHA256 PDF |
|---|---:|---|---|
| FICHA: 05/11/2026 - Caracterizaciones de la filosofía primera (segunda parte) | 24 | [FICHA_caracterizaciones_de_la_filosofia_primera_2da_parte_05_11_2026.md](../../bibliografia/teorico/unidad_5/FICHA_caracterizaciones_de_la_filosofia_primera_2da_parte_05_11_2026.md) | `8be4973bd3031bd80735547999146b6c22498565370a4e56d65afdc5df47c9aa` |
| Exposición breve de la metafísica aristotélica - Alfonso Gómez-Lobo | 19 | [gomez_lobo_exposicion_breve_de_la_metafisica_aristotelica.md](../../bibliografia/teorico/unidad_5/gomez_lobo_exposicion_breve_de_la_metafisica_aristotelica.md) | `50edc012e5eb6f27b862b47aee3ae37bfd84441c7776581ac4d42ce5cdb901ea` |
| Guía de lectura de la Metafísica de Aristóteles, pp. 209–231 - Giovanni Reale | 24 | [reale_guia_metafisica_caracterizaciones_filosofia_primera.md](../../bibliografia/teorico/unidad_5/reale_guia_metafisica_caracterizaciones_filosofia_primera.md) | `100d9fe3cf1c55e4775acaa11026b3e4490d4f5ce127a9c222ff739b2254014d` |
| Selección de textos de Epicuro (2.º cuatrimestre 2026) | 6 | [seleccion_de_textos_de_epicuro_2c_2026.md](../../bibliografia/teorico/unidad_6/seleccion_de_textos_de_epicuro_2c_2026.md) | `90ecc9d34bb566242a8e53b2c657410b44937f4b074840a6fdfb9d3751d2750f` |

- Ficha: cotejo por páginas y corrección de diagramas de pp. 4/8/16/17, encabezados y continuidad; 24 marcas de página.
- Gómez-Lobo: 19 páginas, 23 notas y 23 llamadas; límites START/END pareados, llamadas superscript; notas fragmentadas reagrupadas según fuente.
- Epicuro: 6 páginas, once textos, encabezado docente conservado y suplementos entre ángulos escapados para no perder texto al renderizar. Los números 141/142 aparecen en la fuente sin cuerpos de nota: se conservaron sin inventar notas.
- Reale: portada + páginas impresas 209–231 (24 páginas PDF). Hoja de contacto completa y cotejo ampliado de diez páginas críticas; corregidos espaciado OCR, fórmulas espurias, griego y palabras partidas. El folio 226 no es una nota al pie. No se observan notas al pie reales en el extracto. No equivale a edición crítica cotejada letra por letra.

## Integración y prueba

Bibliografía, README, unidades 5/6, Cursada (ambas tablas), notas de las clases y Cronograma actualizados. Se añadieron cuatro lecturas y ocho asignaciones (tipo + segundo parcial), conservando entradas anteriores. No se editaron estados personales de lectura.

QA visual en servidor oficial aislado de **solo lectura**, puerto 18767, mismo código/datos de Tauri: Historia → MATERIAL EXÁMENES → **2º parcial seleccionado** muestra los cuatro materiales. Se abrieron Soares y Epicuro y se verificó renderizado y conteo 24/6 páginas tras correcciones. El binario Tauri debug no fue accesible por Computer Use; no se afirma QA nativo independiente. `git diff --check` pasó. No commit ni push.
