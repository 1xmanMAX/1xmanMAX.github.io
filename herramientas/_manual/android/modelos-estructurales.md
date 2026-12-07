# Modelos estructurales

Mira en 3D los modelos de cálculo de SAP2000, ETABS, SAFE, CSiBridge, STAAD.Pro, OpenSees y Robot.

## Para qué sirve

Para revisar un modelo de cálculo estructural fuera de la oficina: ver sus nudos, vigas, columnas, losas y apoyos en 3D, y consultar las secciones, cargas y propiedades de cada elemento.

## Cómo se usa

1. Exporta el modelo a texto desde el programa de cálculo (ver la tabla de abajo) y mándalo a un chat de PinDesk.
2. Toca el archivo. Se abre en el visor 3D. (captura: un pórtico de SAP2000 en el visor 3D)
3. Gira, mueve y amplía como en cualquier [modelo 3D](modelos-3d-bim.md).
4. Toca un elemento para ver su ficha: **Etiqueta**, **Sección**, **Forma**, **Medidas**, **Longitud**, **Nudo I** y **Nudo J**, **Ángulo**, **Espesor**, **Tipo de apoyo**, **Restricciones**, cargas… (vídeo: tocar una viga y ver su sección y su longitud, 6–8 s)
5. Usa **Niveles y categorías** para dejar a la vista solo **Vigas**, **Columnas**, **Losas**, **Muros**, **Apoyos**, **Cargas**, etc.

## Qué archivos se abren

| Programa | Archivo que se abre | Cómo obtenerlo |
|---|---|---|
| SAP2000 | .s2k (y la copia .$2k) | File › Export › SAP2000 .s2k Text File |
| ETABS | .e2k (y .$et) | File › Export › ETABS .e2k Text File |
| SAFE | .f2k (y .$sf) | File › Export › SAFE .f2k Text File |
| CSiBridge | .b2k (y .$br) | File › Export › CSiBridge .b2k Text File |
| STAAD.Pro | .std | El archivo del modelo |
| OpenSees | .tcl | El guion del modelo |
| Robot | .str | File › Save As, tipo «STR files» |
| CYPECAD, Tekla Structures | .ifc | Exporta a IFC y ábrelo como [modelo BIM](modelos-3d-bim.md) |

PinDesk reconoce también un modelo aunque venga sin extensión o como .txt, mirando por dentro.

## Archivos binarios

Los archivos binarios propios de cada programa (.sdb, .edb, .fdb, .bdb y sus copias) no se pueden dibujar. Al abrirlos, PinDesk te enseña lo que sí puede leer (programa, versión, formato) y **Cómo verlo aquí**: los pasos para exportar el modelo a texto. Si el archivo es otra cosa (una base de datos, un comprimido RAR o 7z), también te lo dice.

## Sin internet

Funciona sin conexión.

## Privacidad

El modelo se lee en el teléfono; no se sube a ningún sitio.

## Cómo funciona por dentro

PinDesk lee el texto que exportan estos programas (las tablas de nudos, barras, áreas, secciones y cargas) y construye con ello un modelo 3D con la forma real de cada sección. Con los binarios solo lee la cabecera, que basta para decir qué programa y qué versión los guardó.
