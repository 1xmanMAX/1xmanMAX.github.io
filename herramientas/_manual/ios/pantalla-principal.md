# Pantalla principal y Funciones

Cómo se organiza PinDesk en el iPhone y en el iPad, y la rejilla de Funciones.

## Para qué sirve

La pantalla principal es el punto de partida: la lista de chats, el buscador, el acceso a Sincronizar y Ajustes y el botón **+**. Con el interruptor **Chat · Funciones** cambias entre tus chats y una rejilla con todas las herramientas de PinDesk.

## Cómo se usa

1. **Chat** enseña tus chats; **Funciones** enseña la rejilla de herramientas.
2. La lupa busca en todos los chats («Buscar en los chats»); el botón de destellos abre el agente («Escribe o pulsa el micrófono…»).
3. El botón **+** ofrece **Chat normal**, **Chat compartido**, **Chat compartido en la nube** y **Unirse con un código**, y debajo **Capturar** y **Pines abiertos**.
   (captura: el menú del botón +)
4. Mantén pulsado un chat para **Cambiar el nombre…**, **Archivar**, **Compartir…**, ponerle o **Quitar imagen de logo** o **Borrar**. **Elegir varios** permite borrar varios a la vez; **Chats borrados…** y **Archivados** los recuperan.

## En el iPad y en el iPhone

- **iPad**: dos columnas, la pantalla principal a la izquierda y lo abierto a la derecha (el chat, una función, Ajustes o Aparatos).
- **iPhone** (y el iPad en Slide Over o en Split View estrecha): una sola columna; lo abierto entra encima con **‹** para volver. Ajustes y Aparatos salen en una hoja.
  (vídeo: abrir un chat en el iPad y en el iPhone)

## La rejilla de Funciones

- **Grabar reunión**: clase o reunión, con capturas y transcripción.
- **Nuevo lienzo** y **Cuaderno de hojas** (un lienzo en hojas A4 una debajo de otra).
- **Tareas**, **Timeline**, **Horario** y **Capturas** (la galería).
- **Figuras** y **Cuadernos**.
- **Abrir un archivo**: PDF, Word, Excel, PowerPoint, planos y 3D.
- **Asistente** y **Color del tema**.

## La cámara para la reunión del PC

Mientras un PC de tu grupo graba una clase o reunión, junto al **+** aparece un botón de cámara, **Foto para la reunión del PC**: lo que fotografíes llega a esa grabación en su minuto.

## Cómo funciona por dentro

La app mira el ancho de la ventana: con espacio pone dos columnas como una tablet y, si es estrecha, una pila como en el móvil Android. El buscador y la rejilla leen los datos del núcleo en Rust, el mismo que en el resto de plataformas. El botón de la cámara aparece porque el iPhone pregunta de vez en cuando a los aparatos del grupo si alguno está grabando.
