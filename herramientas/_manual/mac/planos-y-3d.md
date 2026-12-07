# Planos y modelos 3D

Abre planos DWG y DXF, modelos BIM/IFC y Revit, y nubes de puntos, sin AutoCAD.

## Para qué sirve

Para ver, medir, anotar e imprimir planos en la obra o en clase sin instalar programas de CAD. El mismo visor abre modelos 3D por niveles y categorías y te deja recorrerlos a pie.

## Cómo se usa

1. Abre el plano desde su mensaje en el chat o con **Abrir documento…**.
2. Muévete con el ratón o el trackpad; **Ver el plano entero (F)** lo encuadra.
3. **Medir (M)** mide distancias; **Borrar las cotas** las quita.
   (vídeo: medir una pared en un plano DWG)
4. **Capas** enciende y apaga capas (**Todas**, **Ninguna**).
5. **Buscar en los textos (⌘F)** busca un rótulo en el plano.
6. **Ver en 3D (3)** pasa al modelo cuando lo hay.

## Imprimir y exportar

- **Marcos**: arrastra para poner un marco; **Supr** quita el último y ⌘P imprime los marcos. **I** sale del modo marco.
- **Exportar: HTML, PDF, PNG, DXF… (⌘E)** y **Imprimir (⌘P)**.

## Letras del plano

Si el plano pide tipos de letra que no tienes, **Letras del plano (L)** te dice cuáles faltan y deja **Añadir letras (SHX, TTF, OTF, TTC)…**. Las SHX suelen estar en la carpeta Fonts de AutoCAD o junto al plano que te mandaron.

## Coordenadas y satélite

En planos de obra civil: **Coordenadas**, **Sistema de coordenadas**, **Abrir en el mapa**, los puntos COGO con **Copiar los puntos COGO (CSV)**, la **Ortofoto** con su opacidad y la **Vista de satélite** con su **Velo**.
(captura: un plano con la vista de satélite debajo)

## Modelos 3D

Abre modelos IFC y Revit (`.rvt`, `.rfa`) y modelos de cálculo de estructuras.

- **Niveles y categorías (L)**, **Aislar lo elegido** y **Ver todo**.
- **Propiedades de lo elegido**: categoría, nombre, nivel, volumen, áreas.
- **Caja de sección (C)** y **Quitar corte (⇧C)**.
- **Planta: desde arriba (P)**, **Aristas (E)** y **Ver el modelo entero (F)**.
- **Modo paseo**: recorre el edificio a pie, agachado o corriendo, con brújula y **Ajustes del paseo** (sensibilidad, campo de visión, balanceo y ojo de pez).
- En Revit: **Vistas del modelo**, **Láminas** y **Todas las láminas en un PDF**.
- **Exportar lo que se ve (⌘E)** e **Imprimir los marcos (⌘P)**.
  (vídeo: modo paseo dentro de un modelo IFC)

## Sin internet

Todo funciona sin conexión salvo la **Vista de satélite**, que descarga el fondo de internet («Sin conexión: el fondo de satélite no se puede descargar»).

## Cómo funciona por dentro

El núcleo en Rust (el mismo que en Windows) lee el plano o el modelo y lo prepara en capas; el Mac lo dibuja con Metal, la tecnología gráfica de Apple, por eso necesita un Mac con Metal. Las anotaciones y los marcos se guardan con el mismo formato que en Windows y Android.
