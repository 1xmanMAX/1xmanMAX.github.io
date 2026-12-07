# Lienzo y Apple Pencil

Una pizarra infinita para dibujar con el Apple Pencil o con el dedo.

## Para qué sirve

Para croquis, esquemas, apuntes a mano o para calcar encima de una foto. Las herramientas son las mismas del Mac y Windows, y el dibujo se sigue en cualquier aparato.

## Cómo se usa

1. En un chat, adjunta un **Lienzo**, o en Funciones pulsa **Nuevo lienzo** o **Cuaderno de hojas**.
2. Dibuja con el Apple Pencil. En el iPhone, que no tiene Pencil, el dedo pinta directamente.
   (vídeo: dibujar con el Apple Pencil y mover la vista con el dedo)
3. En el iPad, si quieres que el dedo también pinte, activa **Dibujar con el dedo**; tócalo de nuevo para que el dedo vuelva a mover la vista.
4. **Ver todo el dibujo** encuadra todo lo dibujado.

## Detalles

### Figuras y tablas

**Figuras** abre tu biblioteca de figuras; **Tabla** mete una tabla en el lienzo.

### Hojas

Un lienzo puede tener hojas: **Añadir hoja**, **Subir la hoja**, **Bajar la hoja**, **Papel de la hoja…** y **Quitar la hoja**.

### Compartir

**Compartir…** exporta el lienzo para mandarlo.

## Sin internet

El lienzo funciona entero sin conexión.

## Cómo funciona por dentro

El Apple Pencil se lee con PencilKit y UITouch, que dan la presión y la inclinación de la punta. El dibujo lo guarda el núcleo en Rust con el formato de Excalidraw, el mismo de Windows, Mac y Android. Para saber si hay Pencil, la app mira el modelo del aparato: en un iPhone el dedo pinta desde el principio.
