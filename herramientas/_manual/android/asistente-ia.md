# Asistente de IA

Pregúntale lo que quieras, pídele un dibujo, una gráfica, un plano o un documento, o deja que maneje PinDesk por ti.

```escena asistente
alt: En la lista de chats se toca la píldora de abajo a la izquierda y se abre el panel del agente con «Dime qué hacer: abre las tareas, inserta una tabla, resume esta página» y el campo «Di algo…».
pie: El agente vive en una píldora en todas las pantallas. Le dices qué hacer («abre las tareas», «resume esta página») y lo hace tocando la app por ti.
```

::: situacion
Vas cargado de bolsas y te acuerdas de que mañana hay que llamar al fontanero: tocas la píldora, le dices «apunta llamar al fontanero mañana a las 9» y la tarea queda hecha.
:::

## Cómo se usa

1. Toca el mosaico **Asistente** en Funciones. Se abre un chat que dice «Pregunta, pide un dibujo o una gráfica».
2. Escribe o dicta tu pregunta y envíala. Puedes adjuntar fotos, PDF y otros archivos con el clip.
3. La respuesta llega en el chat. Debajo tienes **🔊 Escuchar** y **Reportar respuesta**; en el menú del mensaje, **Guardar como receta**.
4. Para empezar de cero, toca **Conversación nueva**.
5. Para usar el agente desde cualquier pantalla, toca la píldora de abajo a la izquierda: el micrófono para hablarle o «…» para escribirle. ![La píldora del agente, abajo a la izquierda de la lista de chats](foto:asistente/001)

## Quién contesta

En **Ajustes › Asistente › Quién contesta** eliges **Claude** o **DeepSeek**.

- Si has iniciado sesión con la [cuenta opcional](cuenta-opcional.md), el asistente puede contestar sin que pongas ninguna clave. Esto depende del servicio de PinDesk y necesita el servicio disponible.
- Si prefieres, toca **Usar mi clave**, pega tu clave del proveedor (**Pega la clave**), **Guardar** y **Probar**. Se guarda cifrada en el teléfono y no viaja a tus otros aparatos. **Conseguir una clave** te lleva a la web del proveedor.
- Con Claude puedes elegir la **Calidad de las respuestas**: **Automática** (se adapta a lo que pides), **Máxima** (piensa siempre a fondo) o **Ahorro** (más rápida).

Si no hay ni clave ni sesión, el asistente te lo dice: «Falta la clave de…: pégala en Ajustes › Asistente».

## Los puntitos de estado

En la cabecera de la pantalla principal, unos puntitos de color te dicen si cada IA responde: **funciona**, **sin clave**, **sin conexión**, **la clave no es válida**, **el servicio falla** o **aún sin comprobar**. Tócalos para ver el detalle.

## Qué puede crear

| Pides | Recibes |
|---|---|
| Un dibujo o un esquema | Un dibujo (SVG) adjunto en el chat, que se abre con su visor. |
| Una gráfica o un cálculo con tus datos | Se calcula con Python dentro del teléfono (la primera vez baja Python, unos 20 MB). |
| Un plano sencillo («una casa de 8 × 10 con dos dormitorios») | Un plano que abres en el [visor de planos](planos-cad.md). |
| Un Excel, un Word, un PowerPoint o un PDF | Un archivo de verdad, adjunto en el chat. Se prepara en el servicio de PinDesk y necesita el servicio disponible. |
| Una mini app («un cronómetro de intervalos») | Una pequeña herramienta que se abre en PinDesk. |

## Preguntar sobre lo que ves

- **En un plano**: toca **Preguntar al asistente sobre esta zona**, arrastra sobre la parte que te interesa y escribe tu pregunta (por ejemplo, «¿Qué hay en esta zona del plano?»).
- **En un PDF, una foto o un documento**: compártelo en el chat del asistente y pregúntale.
- **En una clase grabada**: desde la grabación puedes pedir un resumen o hacerle preguntas. Ver [Voz, reuniones y clases](voz-y-dictado.md).

## El agente en todas las pantallas

En **Ajustes › Asistente › Agente en todas las pantallas**:

- **Enseñar la píldora del agente**: la píldora pequeña abajo a la izquierda. Se activa solo al tocarla: no escucha nada hasta entonces, ni con la app en segundo plano.
- **Hablarle y que conteste en voz alta** y **Seguir escuchando tras contestar**, para usarlo con manos libres.
- **Dejar que el agente maneje la app**: lee lo que hay en cada pantalla (botones, campos, listas) y lo toca por ti.
- Antes de borrar, mandar o compartir algo, te pregunta.

### Conectores

En **Conectores** puedes añadir servidores MCP (por ejemplo, Google Drive, Notion, GitHub o uno tuyo) cuyas herramientas puede usar el agente. Toca **Añadir conector**, pon la dirección (tiene que empezar por https://) y elige **Cómo entra**: **Sin nada**, **Iniciar sesión (OAuth)** o **Cabecera con token**. Luego toca **Añadir y probar**. Las herramientas que solo leen se usan directamente; las que pueden borrar o cambiar datos te preguntan antes. Los tokens se guardan cifrados solo en este teléfono.

## Herramientas del asistente

En **Ajustes › Asistente › Herramientas del asistente**:

- **Buscar en internet y leer páginas**: para contestarte con información actual («mira el horario en la web de la universidad»). Busca con DuckDuckGo o, si pones tu clave opcional, con **Brave Search**.
- **Navegar por la web con el agente**.
- **TypeSafe (Jev)**: con tu propia clave, un modelo que maneja la app más rápido y razona lo que hace falta.

## Avanzado

En **Ajustes › Asistente › Avanzado del asistente**: **Pensar antes de contestar**, **Mandar trozos de tus documentos a la nube** (para preguntar sobre documentos largos), **Leer las respuestas en voz alta** y **Lo dictado se queda en la caja** (para revisarlo antes de mandarlo).

## Recetas

**Guardar como receta** convierte una petición que repites («resume los mensajes de hoy del chat de la obra») en una receta que lanzas con un toque. Las recetas viajan a tus otros aparatos con la sincronización.

## Reportar una respuesta

Si una respuesta es ofensiva o peligrosa, toca **Reportar respuesta** debajo de ella. También tienes **Reportar contenido de la IA** en **Ajustes › Privacidad y datos**.

## Sin internet

El asistente necesita internet: tu pregunta va al proveedor de IA. Sin conexión, los puntitos lo dicen («sin conexión») y el resto de PinDesk sigue funcionando. Los cálculos con Python se hacen en el teléfono, pero el asistente que los escribe necesita red.

## Privacidad

Lo que preguntas y lo que adjuntas va al proveedor que contesta: al servicio de PinDesk si usas la cuenta, o directamente al proveedor si usas tu propia clave. Tus claves se guardan cifradas en el teléfono y no se sincronizan. Los documentos solo se mandan en trozos a la nube si activas esa opción. El agente no escucha hasta que tocas su píldora.

::: plegado Cómo funciona por dentro
El chat del asistente es un chat más de PinDesk: cada pregunta y cada respuesta son mensajes guardados en el teléfono. Al preguntar, PinDesk manda al modelo de IA tu mensaje con lo que adjuntas y la lista de herramientas que puede usar (crear un archivo, correr Python, buscar en la web…). Cuando el modelo pide una herramienta, PinDesk la ejecuta (en el teléfono o en el servicio) y le devuelve el resultado, hasta tener la respuesta. El agente funciona igual, pero sus herramientas son las acciones de la app y los botones de la pantalla.
:::
