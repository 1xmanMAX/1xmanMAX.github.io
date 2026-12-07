# Estado y novedades de PinDesk para Mac

En qué punto está la versión de Mac, qué ya funciona y qué falta.

## Para qué sirve

Esta página te cuenta con franqueza dónde está PinDesk para Mac antes de que inviertas tiempo en él. Se actualiza cuando cambia algo importante.

## El estado, en corto

- **En desarrollo activo.** La app es nativa (Swift sobre el mismo núcleo en Rust que Windows) y ya trae casi todo lo de Windows: barra de menús, capturas, pines y pin en vivo, proyectos como chats, lienzo, lectores de documentos, planos y modelos 3D, grabación de pantalla y de clases, asistente, sincronización, Siri y Atajos, Compartir y Vista Rápida.
- **Sin descarga pública.** Todavía no hay un instalador que cualquiera pueda bajar. Las compilaciones de prueba existen, pero no se publican.
- **Sin firma de Apple.** La app no está firmada ni notarizada con una cuenta de desarrollador de Apple. Por eso macOS la bloquea la primera vez y hay que abrirla a mano (lo explica [Instalar](instalar.md)).
- **Requisitos:** macOS 15 o posterior, en Mac con Apple Silicon o con Intel.

## Cómo se usa esta página

1. Mira **Lo que ya funciona** para saber qué puedes probar.
2. Mira **Lo que falta** antes de confiarle trabajo importante.
3. Vuelve más adelante: la versión de Mac se pone al día con la de Windows cada pocos días.

## Lo que ya funciona

- Capturar zona, ventana, pantalla, con scroll, con retardo, GIF y texto de una zona. Ver [Capturar](capturar.md).
- Pines flotantes, pin en vivo de una zona, pines de herramienta (nota, tareas, cronómetro…). Ver [Pines y pin en vivo](pines.md).
- Proyectos como chats, con notas, fotos, archivos, notas de voz y recordatorios. Ver [Proyectos y chat](proyectos-y-chat.md).
- Lienzo, lectores de PDF, Word, PowerPoint, EPUB, Excel, Markdown y HTML, planos DWG/DXF y modelos 3D.
- Grabar la pantalla (⌃⌥R) y grabar clases o reuniones con capturas y transcripción.
- Sincronización por Wi‑Fi con Windows y Android, envío con código y chats compartidos.
- Siri y Atajos, la extensión Compartir y la Vista Rápida del Finder.

## Lo que falta

- **Descarga pública** y **firma y notarización de Apple**.
- **Probar la sincronización a fondo** con Windows y Android y con proyectos grandes.
- Abrir **Word y PowerPoint antiguos** (`.doc`, `.ppt`) en el visor propio, como en Windows.
- Algunos detalles de interfaz para que quede idéntica a la de Windows.
- **Apple Intelligence** como motor del asistente solo existe en macOS 26 y en compilaciones hechas con el Xcode nuevo; las compilaciones de prueba actuales se hacen con el SDK de macOS 15, así que el asistente necesita una clave de Claude o DeepSeek.
- La compilación automática de prueba no siempre está en verde: el último cambio grande (7 de diciembre de 2026) todavía no pasaba todas las comprobaciones.

## Novedades recientes

- **7 de diciembre de 2026:** llega al Mac lo de Windows 0.25.8 y 0.25.9: subtareas, el chat de Ejemplos y la lista de «funciones que uso».
- **7 de diciembre de 2026:** lo de Windows 0.25.3 a 0.25.7: deshacer al borrar una clase, el formulario del punto, marcos, las piezas «Mías» del lienzo, niveles de aviso de las tareas y el menú rápido.
- **5 de diciembre de 2026:** panel lateral del chat y Tareas solo con Kanban y Horario.
- **29 de noviembre de 2026:** visor de puntos v2 (3D, perfil por sección y medir) y fondo de satélite en el visor de planos.

## Cómo funciona por dentro

PinDesk para Mac comparte con Windows el núcleo escrito en Rust: el formato de los proyectos, la sincronización, el lienzo, los lectores y el asistente. Encima, la interfaz está escrita en Swift con las herramientas de Apple (ScreenCaptureKit, PDFKit, Vision, Metal). Cada pocos días se traen al Mac los cambios de Windows. Cada cambio se compila y se prueba automáticamente en un Mac en la nube.
