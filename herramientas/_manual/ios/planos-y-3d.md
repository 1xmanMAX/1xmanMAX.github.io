# Planos y modelos 3D

Planos DWG y DXF, modelos 3D, replanteo y nubes de puntos en el iPad y el iPhone.

## Para qué sirve

Para llevar los planos a la obra en una tablet: verlos, medir, anotar con el Apple Pencil, recorrer el modelo en 3D y hacer replanteo con puntos.

## Cómo se usa

1. Abre el plano desde su mensaje o con **Abrir un archivo** en Funciones.
2. Mueve y amplía con los dedos.
3. Anota encima con el Apple Pencil.
   (vídeo: anotar un plano DWG con el Apple Pencil en el iPad)
4. Si el plano tiene modelo, ábrelo en 3D y recórrelo en modo paseo.

## Detalles

### Replanteo y levantamiento

Desde el clip del chat, **Levantamiento** adjunta un archivo de puntos (por ejemplo PNEZD). El visor de replanteo enseña los puntos con su perfil en elevación.

### Satélite

Los planos con coordenadas pueden mostrar un fondo de satélite debajo.

### Revit

Los modelos de Revit se abren con sus otras vistas.

## Sin internet

Todo funciona sin conexión salvo el fondo de satélite, que se descarga.

## Cómo funciona por dentro

El núcleo en Rust lee el plano o el modelo, igual que en Windows y Mac, y el iPad lo dibuja con Metal, la tecnología gráfica de Apple. Las anotaciones se guardan con el mismo formato en todas las plataformas.
