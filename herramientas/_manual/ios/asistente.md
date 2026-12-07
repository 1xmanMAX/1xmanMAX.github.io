# Asistente

Pregunta, pide un dibujo o apunta tareas hablando o escribiendo.

## Para qué sirve

El asistente de PinDesk contesta preguntas, lee un PDF o una foto, dibuja en el lienzo y apunta tareas y notas por ti. También puedes pedírselo desde Siri.

## Cómo se usa

1. En Funciones pulsa **Asistente** («Pregúntale lo que quieras»), o el botón de destellos de la pantalla principal.
2. Escribe o pulsa el micrófono y habla.
   (vídeo: pedir «apunta revisar el plano mañana a las 9» al asistente)
3. Abre el resultado donde corresponda: el lienzo, la tarea o el chat.

## Quién contesta

- **Claude** o **DeepSeek**, con tu propia clave, que se pone en Ajustes.
- **Apple Intelligence**, en el propio aparato y sin clave, en los aparatos y versiones de iOS que lo admiten.

## Desde Siri

La acción **Preguntar al asistente** le pide algo al asistente de PinDesk y dice en voz alta lo que contesta (ver [Widgets, Siri, Compartir y Safari](widgets-siri-y-compartir.md)).

## Sin internet

Sin conexión solo puede contestar Apple Intelligence, cuando está disponible.

## Privacidad

Las claves se guardan en el Llavero del aparato. Lo que preguntas a Claude o DeepSeek sale hacia ese servicio con tu clave; con Apple Intelligence no sale del aparato.

## Cómo funciona por dentro

Las herramientas del asistente están definidas una sola vez en el núcleo en Rust, las mismas que en Windows y Mac. La app manda la pregunta al motor elegido y, cuando el motor pide una herramienta (dibujar, apuntar una tarea), el núcleo la ejecuta y devuelve el resultado.
