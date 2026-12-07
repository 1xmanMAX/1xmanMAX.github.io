# Capturar

Fotos, documentos escaneados, imágenes de Fotos y capturas de la propia PinDesk, con un editor para anotarlas.

## Para qué sirve

iOS no deja que una app capture la pantalla de otras apps. Por eso PinDesk captura de otras formas: con la cámara, con el escáner de documentos, desde Fotos, pegando del portapapeles o capturando lo que se ve dentro de PinDesk. Después lo anotas y lo mandas a un chat.

## Cómo se usa

1. Pulsa **+** › **Capturar** (o el control **Capturar** del Centro de control, ver [Widgets, Siri, Compartir y Safari](widgets-siri-y-compartir.md)).
2. Elige: **Hacer foto**, **Escanear documento**, **Desde Fotos**, **Pegar**, **Capturar PinDesk**, **Capturar PinDesk en 3 s**, **Captura larga (con scroll)**, **Anotar la pantalla**, **Grabar PinDesk** o **Grabar GIF de PinDesk**.
   (vídeo: la hoja de capturar y escanear un documento)
3. En el editor de captura, dibuja encima, usa **Recortar (⌘6)** o la **Lupa** para ver el color en HEX y RGB (⌘7), con **Deshacer** y **Rehacer**.
4. Termina con **Al chat**, **Pinear**, **Copiar**, **Sacar el texto**, **Compartir**, **Guardar en la galería**, **Guardar en Fotos** o **Descartar**.
   (captura: el editor de captura con su barra de acciones)

## Detalles

### Medidas y repetir zona

Puedes escribir unas medidas exactas y pulsar **Poner estas medidas**, o **Repetir la última zona (R)**. **Volver a la foto entera** deshace el recorte.

### Captura larga

**Captura larga (con scroll)** captura entera una pantalla de PinDesk que tiene desplazamiento, como un chat largo. Si no hay nada con desplazamiento, lo dice.

### Grabar PinDesk

**Grabar PinDesk** y **Grabar GIF de PinDesk** graban lo que pasa dentro de la app; **Parar la grabación** o **Parar el GIF** termina.

### Al chat

**Al chat** te deja elegir el proyecto con un buscador; si no eliges, va a **Mensajes guardados**.

## Sin internet

Todo funciona sin conexión, incluido sacar el texto de una imagen.

## Privacidad

Las capturas se guardan dentro de PinDesk, en tu aparato. Solo van a Fotos si eliges **Guardar en Fotos**.

## Cómo funciona por dentro

La foto y el escáner usan la cámara y VisionKit, el escáner de documentos de Apple. Sacar el texto lo hace Vision, el reconocimiento de texto de Apple, en el propio aparato. Las capturas de PinDesk se hacen dibujando la propia ventana de la app, porque iOS no da acceso a la pantalla de otras apps.
