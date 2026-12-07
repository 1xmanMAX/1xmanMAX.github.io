# Lienzo

Una pizarra infinita para dibujar, esquematizar y anotar, la misma en todos tus aparatos.

## Para qué sirve

El lienzo sirve para croquis, esquemas, mapas de ideas o para trabajar encima de una captura. Sus herramientas son las mismas que usas para anotar documentos y planos, así que lo aprendes una vez.

## Cómo se usa

1. En un chat, pulsa **Adjuntar › Lienzo** (o **Lienzo nuevo**).
2. Elige una herramienta en la barra y dibuja.
   (vídeo: dibujar un rectángulo, una flecha y un texto en el lienzo)
3. Deshaz con ⌘Z y rehaz con ⇧⌘Z.
4. Cierra con **Cerrar el lienzo**: se guarda solo en el chat.

## Las herramientas

### Elegir de otra forma

**Seleccionar**, **Lazo**, **Bolita** y **Zona (copia recortada)**.

### Trazar a mano

**Lápiz**, **Grafito**, **Resaltador** y **Bote de relleno**.

### Formas

**Rectángulo**, **Elipse**, **Rombo** y **Arco**.

### Flechas y líneas

**Flecha**, **Flecha a pulso**, **Línea** y **Flecha de codos**.

### Arreglar lo trazado

**Recortar**, **Extender**, **Soldar vértices** y **Copiar estilo**.

### Texto y nombres

**Texto**, **Numerito** y **Punto**.

### Tapar y señalar

**Pixelar (mosaico)**, **Lupa**, **Foco** y **Puntero láser**.

### Medir

**Cota**, **Calibrar escala** y **Escala gráfica**.

### Otras

**Marco** (para imprimir o exportar por partes), **Imagen** y **Goma**.

## Figuras

El botón de figuras abre la ventana **Figuras**: gráfica de una función, tabla en blanco, pegar una tabla de Excel, plano de funciones, recta de funciones, espacio xyz y tus figuras guardadas. Puedes **Subir SVG** y **Guardar lo elegido** como figura propia. **Piezas** guarda trozos de dibujo para reutilizarlos.
(captura: la ventana Figuras con una gráfica elegida)

## Exportar e imprimir

**Compartir e imprimir › Compartir…** o **Imprimir… (⌘P)**. Al exportar eliges el formato (**Imagen PNG**, **Dibujo SVG** o **Documento PDF**), qué sale (**Todo el lienzo**, **Lo elegido** o **Cada marco**) y si quieres **Fondo transparente**.

## Sin internet

El lienzo funciona entero sin conexión.

## Cómo funciona por dentro

El lienzo lo guarda el núcleo en Rust con el formato de Excalidraw, el mismo que usan Windows y Android, así que un dibujo empezado en el móvil se sigue en el Mac. El Mac lo pinta con Core Graphics, el motor de dibujo de Apple, de modo que se ve nítido a cualquier zoom. Un archivo `.excalidraw` que mandes a otro aparato se abre en su editor.
