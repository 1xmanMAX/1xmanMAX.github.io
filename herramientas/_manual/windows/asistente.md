# Asistente

Un chat con una inteligencia artificial que, además de contestar, hace cosas dentro de PinDesk.

## Para qué sirve

Al Asistente le puedes preguntar por tus documentos, pedirle un resumen, que apunte una tarea, que abra la galería o que busque algo en la web. También tiene una barra flotante, el **Agente en todas las pantallas**, para manejar PinDesk hablándole o escribiéndole desde cualquier sitio.

## Cómo se usa

1. Abre el chat fijo **Asistente** en la lista de chats.
2. Escribe tu pregunta o pulsa el micrófono para dictarla.
3. Si quieres que mire un archivo, adjúntalo o menciónalo («Mencionar: el asistente o dónde dibujar»).
4. Lee la respuesta. **Escuchar** la lee en voz alta.
5. Si te pide elegir, pulsa una opción o **Otro…** y escribe tu respuesta.
   (vídeo: pedir al Asistente un resumen de un PDF del chat y que apunte una tarea)
   (captura: el chat «Asistente» con una respuesta y sus botones)

## Quién contesta

En **Ajustes → Asistente → Quién contesta** eliges el motor: **Claude** (de Anthropic) o **DeepSeek**.

- **Con tu propia clave**: pégala en **Claves de API** y pulsa **Guardar y probar**. Se guarda cifrada en este PC.
- **Con tu cuenta de PinDesk** (opcional): si has iniciado sesión, el Asistente funciona sin poner ninguna clave, con un número de preguntas al día que ves en **Ajustes → Cuenta**. Si pones tu clave, se usa la tuya.

Las órdenes sencillas («apunta pan», «abre la galería») funcionan aunque no haya clave.

## Pedirle algo sin abrir el chat

- En [Buscar en PinDesk](buscar.md) y en [Flow Launcher](flow-launcher.md), escribe `a` y tu pedido: `a resume la última clase`.
- El **Menú rápido** (`Ctrl` + `Alt` + `Q`) tiene **🤖 Orden a la IA sin preguntas**, que la hace directamente.
- En un plano o un documento: **Preguntar al asistente sobre esta zona** o, con un texto elegido, **Preguntar al asistente**.

## El agente en todas las pantallas

Una barra flotante que maneja PinDesk: «abre las tareas», «busca el plano de la casa», «ve al chat de Física». Se enciende en **Ajustes → Asistente → Agente en todas las pantallas** y se abre con su atajo (asígnalo en **Ajustes → Atajos**) o desde la bandeja. Pulsa el micrófono o `Ctrl` + `Espacio` para hablarle, y `Esc` para cerrarla. Puede **Contestar en voz alta**.

## Recetas

Cuando un pedido te sirve, **Guardar como receta** lo deja como un botón para repetirlo con un clic. Puedes cambiarle el nombre, el pedido o el icono, moverla o borrarla.

## Conectores

En **Ajustes → Asistente → Conectores** puedes añadir servidores MCP (por ejemplo, Google Drive, Notion o GitHub) para que el agente use sus herramientas. Lo que no sea solo leer te lo pregunta antes de hacerlo.

## Sin internet

El Asistente necesita conexión para contestar. Las órdenes sencillas dentro de PinDesk funcionan sin ella.

## Privacidad

Con Claude o DeepSeek, lo que preguntas, lo reciente del chat y lo que adjuntes sale a ese servicio para contestarte. En **Ajustes → Asistente → Tus documentos y la nube** decides si el Asistente puede usar lo que encuentre en tus PDF, notas y chats: **Preguntar**, **Permitir** o **No permitir**. Las búsquedas en la web van por DuckDuckGo o Brave Search, sin cookies ni tu clave.

## Cómo funciona por dentro

El Asistente manda tu pregunta al motor elegido junto con una lista de las cosas que puede hacer en PinDesk (apuntar tareas, abrir ventanas, buscar…). Cuando el motor decide usar una, PinDesk la hace en tu equipo y le devuelve el resultado para que siga. Si propone cambiar un archivo, te enseña los cambios y el original no se toca hasta que pulsas **Aceptar**.
