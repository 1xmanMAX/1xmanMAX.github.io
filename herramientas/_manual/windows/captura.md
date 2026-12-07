# Captura de pantalla

Un atajo, eliges la zona y decides al momento qué hacer con ella.

## Para qué sirve

La captura es la puerta de entrada de PinDesk. Con `Ctrl` + `Alt` + `X` eliges una zona, una ventana o la pantalla entera, la anotas si hace falta y la copias, la dejas flotando, la mandas a un proyecto, sacas su texto o la guardas. También captura páginas largas con scroll, graba GIF y saca pines en vivo.

## Cómo se usa

1. Pulsa `Ctrl` + `Alt` + `X` (o **Capturar** en el panel de la bandeja).
2. Elige el modo en la barra de abajo, con el ratón o con su letra:
   - **Zona** (`Z`), **Ventana** (`V`), **Pantalla** (`P`)
   - **Con scroll** (`S`), **Grabar GIF** (`G`), **Pin en vivo** (`L`), **Texto (OCR)** (`T`)
3. Marca lo que quieres. En modo Zona, un clic captura lo que hay bajo el ratón y arrastrar dibuja una zona libre.
4. Ajusta si hace falta: escribe el ancho (**An**) y el alto (**Al**) exactos, usa las proporciones 16:9, 4:3 o 1:1, o pulsa **Repetir la última zona** (`R`).
5. Decide qué hacer: **Copiar** (`Enter`), **Pinear** (`Ctrl` + `P`), **Al chat** (`Ctrl` + `M`), **Texto** (`Ctrl` + `T`), **Guardar** (`Ctrl` + `S`) o **Descartar**.
   (vídeo: una captura completa, de Ctrl Alt X a «Al chat»)
   (captura: la barra de modos con sus letras y la fila de gestos con Alt debajo)

## Anotar antes de mandarla

Después de elegir la zona aparece encima la barra de anotar, sin abrir otra ventana:

- **Lápiz**, **flecha**, **rectángulo**, **texto** y **mosaico**, con las teclas `1` a `5`.
- Cinco colores, tres grosores, deshacer y rehacer.
- El **mosaico** tapa datos (un número de cuenta, una cara) antes de compartir.

(captura: una zona elegida con una flecha y un rectángulo de mosaico encima)

## La lupa y el color

Mientras eliges, una lupa enseña los píxeles bajo el ratón y el código de su color. Pulsa `C` para copiarlo y `Mayús` para cambiar entre HEX y RGB. El formato con el que se copia se elige en **Ajustes → Captura → Formato del color**.

## Al chat en un paso

**Al chat** abre un selector con tus proyectos **Recientes** y un buscador («Buscar proyecto…»). Elige uno, escribe un comentario si quieres («Añade un comentario (opcional)») y pulsa **Enviar**. Verás «Captura enviada a…» con el nombre del proyecto.

## Captura con scroll

En el modo **Con scroll** (`S`) marcas la parte de la ventana que se desplaza y PinDesk baja sola la página y va uniendo los trozos en una sola imagen larga. Para que una página infinita no agote la memoria, hay un tope en **Ajustes → Captura → Alto máximo con scroll**.

## Grabar un GIF

En **Grabar GIF** (`G`) marcas la zona y pulsas para empezar y parar. En **Ajustes → Captura → Grabar GIF** eliges los **Fotogramas por segundo** (para tutoriales bastan 10 o 15) y la **Cortesía antes de grabar**, unos segundos para poner el ratón donde toca.

## Copiar el texto de una imagen

En **Texto (OCR)** (`T`) marcas la zona y el texto queda copiado, listo para pegar. También puedes pulsar **Texto** (`Ctrl` + `T`) en una captura ya hecha. El motor se elige en **Ajustes → Captura → Reconocer texto (OCR)**: **Windows**, que viene con el sistema, o **Indra**, que lee mucho mejor fotos y escaneos y se baja una vez.

## Captura con retardo

¿Necesitas capturar un menú o un aviso que se cierra al pulsar el atajo? Usa **Capturar tras una cuenta atrás** (desde el panel de la bandeja, en **Retardo**). La cuenta atrás se ajusta en **Ajustes → Captura → Captura con retardo**.

## Dónde se guardan

**Guardar** (`Ctrl` + `S`) deja la captura en la carpeta de capturas, que se elige en **Ajustes → Captura → Carpeta de las capturas**. Las capturas guardadas duran 7 días salvo que las conserves: lo ves en la [Galería de capturas](galeria-capturas.md).

## La pila de capturas

Con **Ajustes → Captura → Apilar en la esquina** encendido, cada captura deja un recuadro en la esquina. Un clic en él junta las siguientes, y un `Ctrl` + `V` las pega todas de golpe.

## Sin internet

Capturar, anotar, guardar y sacar el texto con el motor de Windows funcionan sin conexión. Indra necesita internet solo la primera vez, para bajarse.

## Privacidad

Las capturas se guardan en tu PC. El texto se lee en tu propio equipo: la imagen no sale a ningún servidor.

## Cómo funciona por dentro

Al pulsar el atajo, PinDesk congela una imagen de la pantalla y pinta encima su capa para elegir. La ventana que hay bajo el ratón se resalta con su nombre, así un clic basta para capturarla entera. Lo que anotas se dibuja sobre la zona elegida y se funde con ella solo al copiar, pinear o guardar.
