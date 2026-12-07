# Flow Launcher

Busca, apunta y manda cosas a PinDesk sin abrirla, desde el lanzador Flow Launcher.

## Para qué sirve

Si usas Flow Launcher, el plugin de PinDesk te deja buscar en tus chats, tareas, lecciones, notas y archivos, apuntar una tarea, calcular o pedirle algo al Asistente con unas pocas letras. Buscar funciona incluso con PinDesk cerrada.

## Cómo se usa

1. Ten PinDesk instalada y añade el plugin **PinDesk** en Flow Launcher (desde su gestor de plugins).
2. Abre Flow Launcher y escribe `p` y un espacio. Sin nada más, salen las funciones y tus últimos proyectos.
3. Sigue escribiendo para buscar en todo PinDesk, o usa una letra rápida (abajo).
4. Pulsa `Enter` para abrir o hacer lo elegido.
   (vídeo: en Flow, «p t llamar al fontanero» apunta la tarea y «p plano» encuentra el plano)
   (captura: Flow Launcher con resultados de PinDesk)

## Letras rápidas

Escribe `p`, la letra y un espacio:

| Escribes | Qué hace |
|---|---|
| `p t llamar al fontanero` | Apunta la tarea en el Inbox |
| `p n idea` | Nueva nota |
| `p l plano` | Nuevo lienzo |
| `p g muro` | Galería de capturas, buscando «muro» dentro |
| `p c` | Capturar una zona |
| `p u` | Pinear la última captura |
| `p a resume la última clase` | Se lo encarga al **Asistente** en segundo plano |
| `p s` | Sincronizar con tus aparatos (o mandar al móvil la imagen pegada) |

Para el Asistente también valen `p ia …` y `p ? …`. Las lecciones nuevas se apuntan con `p leccion …` o `p aprendi …`.

## Palabras de función

También puedes escribir la función por su nombre: `p tareas`, `p lienzo`, `p nota`, `p grabar`, `p clase` (grabar clase o reunión), `p cuaderno`, `p lecciones`, `p repasar`, `p capturas`… Con `@proyecto` al final, lo nuevo va a ese proyecto.

## Entrar en un chat

`p Física >` abre el chat «Física», de lo último a lo primero. Escribe detrás para buscar dentro de ese chat.

## Calcular

`p = 2x+3=7` resuelve la cuenta al momento, sin abrir PinDesk.

## Pegar imágenes y archivos

Con Flow delante, `Ctrl` + `V` de una imagen o de archivos copiados escribe una ficha (`[img 01]`, `[archivo 01]`): lo que apuntes se manda con eso adjunto.

## Sin internet

Buscar, apuntar, calcular y capturar funcionan sin conexión. Solo la `a` necesita internet, porque usa el Asistente.

## Privacidad

El plugin lee tus datos de PinDesk en tu PC. Solo lo que mandas con la `a` sale hacia el Asistente.

## Cómo funciona por dentro

El plugin es un programa pequeño de PinDesk que Flow arranca con cada búsqueda. Para buscar lee directamente las carpetas de PinDesk, con una caché para ir rápido, por eso no hace falta que PinDesk esté abierta. Para crear, abrir o marcar algo le manda un pedido a PinDesk, que es la única que escribe en tus datos.
