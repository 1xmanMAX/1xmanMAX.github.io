# Capturar

Zona, ventana, pantalla, con scroll, en vivo o solo el texto, y qué hacer con lo capturado.

## Para qué sirve

La captura es la puerta de entrada de PinDesk: eliges un trozo de pantalla y decides al momento si copiarlo, dejarlo flotando, guardarlo en un proyecto o sacar su texto.

## Cómo se usa

1. Pulsa **⌃⌥X** (o **Capturar zona** en el menú de la barra).
2. Arrastra para elegir la zona. La lupa enseña el color bajo el ratón en HEX y RGB; pulsa **C** para copiarlo.
   (vídeo: elegir una zona con la lupa de color)
3. Cambia de modo con su tecla: **Zona Z**, **Ventana V**, **Pantalla P**, **Scroll S**, **En vivo L**, **Texto T**.
4. Para una medida exacta, escribe los píxeles (por ejemplo `1280x720`) e Intro, o elige una proporción (16:9, 4:3, 1:1).
5. Pulsa **Repetir R** para volver a la última zona de esa pantalla.
6. Elige la acción: **Copiar** (Intro o ⌘C), **Pinear**, **Al chat**, **Texto**, **Guardar**, **Guardar como…**, **Grabar** o **Descartar** (Esc).
   (captura: la barra de acciones de una captura)

## Anotar antes de guardar

Mientras la zona está elegida puedes dibujar encima sin abrir otra ventana: lápiz, flecha, rectángulo, texto y mosaico para tapar, con colores, grosores y ⌘Z. Lo dibujado se queda en la imagen.

## Al chat

**Al chat** abre un buscador de proyectos: escribe, elige con las teclas **1–6** o pulsa Intro para el primero. Si no hay proyecto elegido, va a **Mensajes guardados**.
(vídeo: mandar una captura a un proyecto con la tecla 2)

## Otras formas de capturar

### Con scroll

Modo **Scroll S** o **Captura con scroll**: baja por la página y PinDesk cose las partes en una sola imagen. Pulsa **Terminar** al acabar. Bajar solo necesita el permiso de Accesibilidad.

### Con retardo

**Capturar con retardo (3 s)** da tres segundos para abrir un menú antes de capturar. **Esc para parar**.

### Copiar el texto de una zona

**Copiar el texto de una zona** reconoce el texto de la imagen y lo copia, sin guardar la foto.

### Grabar un GIF

**Grabar un GIF**: elige la zona, ajusta los fotogramas por segundo y pulsa **Grabar ↩**; **Parar ↩** termina. El GIF se guarda en tu carpeta de capturas.

### Anotar la pantalla

**Anotar la pantalla** pone una capa transparente encima de todo para dibujar en directo. **Anotar la pantalla congelada** hace lo mismo sobre una foto quieta de la pantalla. La barra tiene **Clic a través**, **Limpiar**, **Copiar**, **Guardar en Mensajes guardados** y **Salir**; Espacio alterna el clic a través.

### Cuentagotas

**Cuentagotas** copia el color de cualquier punto de la pantalla.

## Pila de capturas y gestos con Option

En **Ajustes… › Captura**, apartado **Gestos y pila de capturas**:

- **Apilar las capturas que se copian seguidas**: sale un recuadro en la esquina y ⌘V pega toda la tanda.
- **Gestos con Option en cualquier sitio**: Option + arrastrar con el botón izquierdo copia la zona, con el derecho la pinea y con el central saca un pin en vivo. Necesita el permiso de Accesibilidad y viene apagado.

## Sin internet

Todo funciona sin conexión, incluido el reconocimiento de texto.

## Privacidad

Las capturas se guardan en tu Mac, en la carpeta de capturas de PinDesk. La galería las borra pasados unos días si no las conservas (ver [Galería, Timeline y Buscar](galeria-timeline-y-buscar.md)).

## Cómo funciona por dentro

PinDesk usa ScreenCaptureKit para ver la pantalla y Vision, el reconocimiento de texto de Apple, para el modo Texto. La captura con scroll junta las imágenes con la misma receta que la versión de Windows. El GIF se escribe con ImageIO y se salta los fotogramas repetidos para pesar menos.
