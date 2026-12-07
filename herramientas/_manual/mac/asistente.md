# Asistente y automatizaciones

Un asistente de IA que trabaja con tus documentos, dibuja en el lienzo y apunta tareas, y automatizaciones que se le piden con palabras.

## Para qué sirve

El asistente contesta preguntas, lee un PDF o una foto, calca un dibujo hecho a mano en el lienzo, saca una tabla de una foto y apunta tareas («recuérdame llamar a Ana mañana a las 10»). Las automatizaciones repiten algo solas: al capturar, a una hora, al sincronizar o a mano.

## Cómo se usa

1. Abre **Asistente…** en el menú de la barra.
2. Escribe en «Escribe al asistente…» o pulsa **Dictar** para hablarle.
   (vídeo: pedir «dibuja una casa con un árbol» y abrir el resultado en el lienzo)
3. Adjunta un PDF o una foto con el clip, arrastrándolo o pegándolo.
4. En la respuesta: **Abrir donde lo dice**, **Abrir en el lienzo**, **Guardar en Mensajes guardados** o **Leer en voz alta**.
5. **Nueva** empieza otra conversación; **Ver las conversaciones** muestra las anteriores.

## Quién contesta

En la cabecera eliges el motor: **Claude Haiku** o **DeepSeek**, con tu propia clave, que se pega en **Ajustes… › Asistente** («Pega aquí la clave») y se puede **Probar**. Si falta, el asistente avisa con «Falta la clave de la nube» y un botón **Abrir Ajustes**.

**Apple Intelligence** puede contestar sin clave y sin internet, en el propio Mac, pero solo en macOS 26 y en compilaciones hechas con el Xcode nuevo. Las compilaciones de prueba de hoy no lo incluyen.

## El agente en todas las pantallas

**🤖 Agente en todas las pantallas** abre una barrita para pedir cosas sin cambiar de app: abrir, buscar, crear tareas o notas, ir a un chat. Se puede usar con la voz.

## Llamar a la IA

**Llamar a la IA…** abre una conversación hablada con el asistente.

## Automatizaciones

1. Abre **Automatizaciones…** en el menú de la barra.
2. Pídeselas al asistente con palabras: «cada vez que capture, ponlo en el chat de la obra», «cada día a las 8, resumen de tareas».
3. En la lista verás cuándo corre cada una (**al capturar**, **a su hora**, **al sincronizar** o **a mano**) y su última vez.
4. **Correr ahora**, **Cambiar**, **Encendida**/**Apagada** o **Borrar**.
   (captura: la ventana Automatizaciones con dos reglas)

## Sin internet

Sin conexión solo contesta Apple Intelligence, cuando está disponible. Claude, DeepSeek y Jev necesitan internet.

## Privacidad

Las claves se guardan en el Llavero del Mac. Lo que mandas al asistente en la nube sale hacia el servicio que elijas (Anthropic o DeepSeek) con tu clave; con Apple Intelligence no sale del Mac.

## Cómo funciona por dentro

Las herramientas del asistente (dibujar en el lienzo, leer documentos, apuntar tareas) están definidas una sola vez en el núcleo en Rust, las mismas que en Windows. El Mac solo hace de puente: manda la pregunta al motor elegido y, cuando el motor pide una herramienta, el núcleo la ejecuta y devuelve el resultado.
