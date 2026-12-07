# Lectores de documentos

PDF, Word, PowerPoint, Excel y más, para leer, anotar con el Apple Pencil, escuchar y presentar.

## Para qué sirve

PinDesk abre tus documentos en visores propios: puedes leerlos, anotarlos a mano, escucharlos en voz alta, buscar dentro, imprimir por marcos y presentar un PowerPoint en una pantalla externa.

## Cómo se usa

1. Abre el documento desde su mensaje, o en Funciones con **Abrir un archivo**.
2. Usa **Miniaturas** o **Índice** para moverte, o **Ir a la página**.
3. Anota con el Apple Pencil (o con el dedo si activas **Dibujar con el dedo**).
   (vídeo: subrayar un PDF con el Apple Pencil)
4. **Escuchar (L)** lee en voz alta; **Desplazar sola (D)** avanza sola. Mientras lee: **Párrafo anterior**, **Pausa** y **Párrafo siguiente**.
5. **Buscar (⌘F)** busca en el documento.

## Más opciones

- **Compartir con lo anotado (⇧⌘S)**.
- **Imprimir… (⌘P)** e **Imprimir los marcos… (⌘P)**; **Quitar todos los marcos**.
- **Cambiar el nombre… (⇧⌘R)** (la extensión no cambia).
- **Aligerar el PDF** para que pese menos.
- **Pantalla completa** y **Salir de pantalla completa**.
- Si un PDF está roto, PinDesk enseña una copia limpia.

## Presentar en una pantalla externa

Con un PowerPoint abierto pulsa **Presentar (⌥⌘↩)** con el iPad conectado a un proyector, un monitor o AirPlay: la diapositiva sale entera en la pantalla externa y el iPad pasa a la vista del orador, con la diapositiva actual, la siguiente, las notas y el reloj.
(vídeo: presentar desde el iPad con la vista del orador)

## Sin internet

Los visores y la lectura en voz alta funcionan sin conexión.

## Privacidad

Las anotaciones se guardan aparte del archivo original, dentro del proyecto.

## Cómo funciona por dentro

Los PDF se muestran con PDFKit, el lector de Apple. Word y PowerPoint los maqueta el núcleo en Rust, el mismo que en Windows y Mac. La tinta de cada página se guarda con el mismo formato en todos los aparatos, así que lo anotado en el iPad aparece en el PC.
