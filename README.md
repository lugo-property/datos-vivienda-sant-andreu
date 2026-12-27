# Datos de vivienda en Sant Andreu (Barcelona), por barrio

[Català més avall](#dades-dhabitatge-a-sant-andreu-barcelona-per-barri) · [English below](#housing-data-for-sant-andreu-barcelona-by-neighbourhood)

Precio de venta y alquiler medio en los siete barrios del distrito de Sant Andreu, sacados de las estadísticas oficiales de la Generalitat de Catalunya y puestos en dos CSV fáciles de abrir. Edición del 3.er trimestre de 2026.

![Precio medio del piso usado por barrio de Sant Andreu](graficos/precio-piso-usado-por-barrio-sant-andreu-2026-t3.png)

Entre octubre de 2025 y septiembre de 2026, el piso usado se vendió a 4.626 €/m² construido de media en La Sagrera y a 2.394 €/m² en la Trinitat Vella. En un piso de 70 m² son unos 156.000 € de diferencia dentro del mismo distrito.

Ese precio, puesto en años de alquiler: 31 en el barrio de Sant Andreu y 16 en la Trinitat Vella. La tabla completa, con una calculadora, está en [Cuántos años de alquiler cuesta un piso en Sant Andreu](https://lugo-property.github.io/datos-vivienda-sant-andreu/).

Los barrios, con su precio, están también en un [mapa interactivo](https://lugo-property.github.io/datos-vivienda-sant-andreu/mapa/).

## Qué hay aquí

- `datos/compraventas-sant-andreu-por-barrio-2026.csv`: ventas inscritas, superficie media, precio medio y €/m² construido, por barrio, tipo de vivienda y periodo (tres trimestres de 2026 y tres ventanas de doce meses).
- `datos/alquiler-sant-andreu-por-barrio-2024-2026.csv`: contratos y alquiler medio mensual por barrio y trimestre, desde 2024.
- `datos/anos-de-alquiler-por-barrio-sant-andreu-2026-t3.csv`: precio medio dividido entre doce meses de alquiler medio, por barrio.
- `index.html`: la página con la tabla y la calculadora.
- `mapa/`, `ca/` y `en/`: la página del mapa, en castellano, catalán e inglés.
- `graficos/`: gráficos en PNG, en horizontal y en vertical.
- `informe/`: el resumen en PDF, cinco páginas.
- `metodo/`: los programas que convierten los Excel oficiales en estos archivos (`generar.py`) y calculan los años de alquiler (`generar_pagina.py`).

Los CSV están en UTF-8, con coma como separador y punto decimal. Una celda vacía significa que la Generalitat no publica ese dato.

## Columnas

Compraventas:

| Columna | Contenido |
|---|---|
| `ambito` | `barrio`, `distrito` o `ciudad` |
| `codigo` | código oficial del barrio o del distrito |
| `periodo` | trimestre (`2026-T3`) o ventana de doce meses (`2025-10/2026-09`) |
| `vivienda` | `usada`, `nueva libre` o `total` |
| `compraventas` | número de ventas inscritas en el Registro |
| `superficie_media_m2_construidos` | superficie media, en metros construidos |
| `precio_medio_eur` | precio medio de la vivienda |
| `precio_medio_eur_m2_construido` | precio medio por metro construido |

Alquiler: `contratos` es el número de contratos con fianza depositada y `alquiler_medio_eur_mes`, la renta media mensual.

## Fuentes

- Compraventas: Generalitat de Catalunya, Secretaria d'Habitatge, con datos del Col·legi de Registradors. [Estadística de compraventas de Barcelona](https://habitatge.gencat.cat/ca/dades/indicadors_estadistiques/estadistiques_de_construccio_i_mercat_immobiliari/estadistica-de-les-compravendes/compravendes-habitatges-Barcelona/), archivo `Trimestrals_Barcelona_2026.xlsx`, datos hasta septiembre de 2026.
- Alquileres: Generalitat de Catalunya, Secretaria d'Habitatge, a partir de las fianzas depositadas en el Incasòl. [Alquileres de Barcelona por distritos y barrios](https://habitatge.gencat.cat/ca/dades/indicadors_estadistiques/estadistiques_de_construccio_i_mercat_immobiliari/mercat_de_lloguer/lloguers-barcelona-per-districtes-i-barris/), datos hasta junio de 2026.

Descargadas el 22 de diciembre de 2026.

## Cómo leer las cifras

- Son medias de operaciones cerradas. Los precios de los anuncios y las tasaciones miden otra cosa.
- En un solo trimestre hay barrios con menos de 40 ventas, y su media se mueve mucho. Para comparar barrios va mejor la ventana de doce meses.
- La suma de los barrios no cuadra con el total de la ciudad: la Generalitat no pudo situar en el mapa algunas viviendas.
- El precio de Baró de Viver no se publica.

## Uso

Puedes reutilizar los gráficos, el informe y la ordenación de las tablas con licencia [CC BY 4.0](LICENSE.md), citando a Lugo Property y la fuente de los datos. Los datos originales son de la Generalitat de Catalunya y conservan sus condiciones de reutilización.

Lo prepara [Lugo Property](https://www.lugoproperty.com/), una inmobiliaria familiar de Sant Andreu de Palomar. Estas mismas cifras, explicadas para quien vende o compra, están en la [guía de precios de Sant Andreu](https://www.lugoproperty.com/guias/precio-vivienda-sant-andreu-de-palomar). Hay una página por barrio: [La Sagrera](https://www.lugoproperty.com/sant-andreu-de-palomar/la-sagrera), [Navas](https://www.lugoproperty.com/sant-andreu-de-palomar/navas), [El Congrés i els Indians](https://www.lugoproperty.com/sant-andreu-de-palomar/el-congres-i-els-indians) y [El Bon Pastor](https://www.lugoproperty.com/sant-andreu-de-palomar/el-bon-pastor). Si encuentras un error, abre una *issue*.

---

# Dades d'habitatge a Sant Andreu (Barcelona), per barri

Preu de venda i lloguer mitjà als set barris del districte de Sant Andreu, extrets de les estadístiques oficials de la Generalitat de Catalunya i desats en dos CSV fàcils d'obrir. Edició del 3r trimestre de 2026.

Entre l'octubre de 2025 i el setembre de 2026, el pis de segona mà es va vendre a 4.626 €/m² construït de mitjana a la Sagrera i a 2.394 €/m² a la Trinitat Vella. En un pis de 70 m² són uns 156.000 € de diferència dins del mateix districte.

Amb el que costa un pis de segona mà al barri de Sant Andreu es paguen 31 anys de lloguer mitjà; a la Trinitat Vella, 16. La [taula completa](https://lugo-property.github.io/datos-vivienda-sant-andreu/), en castellà, inclou una calculadora. També hi ha un [mapa de preus per barri](https://lugo-property.github.io/datos-vivienda-sant-andreu/ca/) en català.

A `datos/` hi ha les compravendes i els lloguers; a `graficos/`, els gràfics; a `informe/`, el resum en PDF, en castellà. Una cel·la buida vol dir que la Generalitat no publica aquella dada.

Fonts: Generalitat de Catalunya, Secretaria d'Habitatge, amb dades del Col·legi de Registradors (compravendes, fins al setembre de 2026) i de les fiances dipositades a l'Incasòl (lloguers, fins al juny de 2026). Descarregades el 22 de desembre de 2026.

Pots reutilitzar els gràfics, l'informe i l'ordenació de les taules amb llicència [CC BY 4.0](LICENSE.md), citant Lugo Property i la font de les dades. Ho prepara [Lugo Property](https://www.lugoproperty.com/ca), una [immobiliària de Sant Andreu](https://www.lugoproperty.com/ca/immobiliaria-sant-andreu-barcelona). Les mateixes xifres, explicades, són a la [guia de preus de Sant Andreu](https://www.lugoproperty.com/guias/precio-vivienda-sant-andreu-de-palomar), en castellà.

---

# Housing data for Sant Andreu (Barcelona), by neighbourhood

Average sale prices and rents in the seven neighbourhoods of the Sant Andreu district, taken from the official statistics of the Generalitat de Catalunya and saved as CSV files. Edition: third quarter of 2026.

Between October 2025 and September 2026, resale flats sold for €4,626 per built square metre in La Sagrera and €2,394 in La Trinitat Vella. The [price map by neighbourhood](https://lugo-property.github.io/datos-vivienda-sant-andreu/en/) is in English.

Sales are in `datos/compraventas-sant-andreu-por-barrio-2026.csv` and rents in `datos/alquiler-sant-andreu-por-barrio-2024-2026.csv`. An empty cell means the Generalitat does not publish that figure. Column names are in Spanish and explained in the table above.

You can reuse the charts, the report and the arrangement of the tables under [CC BY 4.0](LICENSE.md), crediting Lugo Property and the source of the data. Prepared by [Lugo Property](https://www.lugoproperty.com/en), [estate agents in Sant Andreu](https://www.lugoproperty.com/en/estate-agents-sant-andreu-barcelona).
