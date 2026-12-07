# Estado y novedades de PinDesk para iPhone y iPad

En qué punto está la versión de iPhone y iPad, qué ya hace y qué falta.

## Para qué sirve

Esta página cuenta con franqueza dónde está PinDesk para iOS y iPadOS, para que sepas qué esperar.

## El estado, en corto

- **Es una app real y universal**: una sola app para iPhone y iPad, con iOS o iPadOS 18 o posterior. Va por la versión 0.2.0.
- **No está en la App Store ni en TestFlight.** No hay forma pública de instalarla.
- **La compilación está rota desde noviembre de 2026.** La última compilación automática correcta es del 8 de noviembre de 2026; desde entonces falla al compilar para el simulador del iPad. El núcleo en Rust sí pasa sus pruebas.
- **Se sigue trayendo lo del Mac**: el último paso (6 de diciembre de 2026) trae lo de Windows 0.25.3 a 0.25.7.

## Cómo se usa esta página

1. Mira **Lo que ya hace** para conocer la app.
2. Mira **Lo que falta** antes de contar con ella.
3. Vuelve más adelante: cuando se pueda instalar se dirá aquí y en [Estado de las plataformas](../estado-plataformas.md).

## Lo que ya hace

- Proyectos como chats, con notas, fotos, archivos, lienzos, tareas y notas de voz. Ver [Proyectos y chat](proyectos-y-chat.md).
- Capturar con la cámara, el escáner de documentos, Fotos o la propia app, y anotar. Ver [Capturar](capturar.md).
- Lienzo con Apple Pencil o con el dedo. Ver [Lienzo y Apple Pencil](lienzo-y-apple-pencil.md).
- Lectores de PDF, Word, PowerPoint, Excel y más, con la presentación en una pantalla externa.
- Planos DWG/DXF, modelos 3D, replanteo y satélite.
- Grabar clases o reuniones con fotos en su minuto.
- Asistente, sincronización con Windows, Mac y Android, chats compartidos.
- Widgets, controles, Siri y Atajos, Compartir y extensión de Safari.

## Lo que falta

- **Arreglar la compilación** para que vuelva a generarse la app.
- **Publicarla**: no hay App Store ni TestFlight, ni fecha.
- **Firmarla**: una copia sin firmar no puede usar la extensión Compartir (lo dice la propia extensión).
- **Sincronizar en segundo plano** es limitado: iOS corta la red cuando la app no está delante, así que se sincroniza con la app abierta y, de vez en cuando, cuando iOS despierta la app.
- **Capturar otras apps** no es posible en iOS: se captura con la cámara, el escáner, Fotos o PinDesk mismo.

## Novedades recientes

- **6 de diciembre de 2026:** panel lateral con lo de cada chat, Tareas solo con Kanban y Horario, la barrita de marcar, satélite sin preguntar la zona y el punto a mano con cinco campos.
- **29 de noviembre de 2026:** borrar un contenedor con lo que lleva, aspecto automático, conectores MCP, barra compacta de lo que suena, piezas de anotar con favoritos y el visor de puntos v2.
- **22 de noviembre de 2026:** cuadernos, cuaderno de hojas, abrir un archivo y color del tema, las tarjetas flotantes Hoy y Próxima clase, y las otras vistas de Revit.

## Cómo funciona por dentro

La app de iOS se construye sobre el mismo núcleo en Rust que el Mac y Windows, compilado para el iPhone, el iPad y su simulador. La interfaz está escrita en SwiftUI y UIKit, con PencilKit para el Apple Pencil, PDFKit, Vision, VisionKit y Metal. Lo nuevo del Mac se trae a iOS cada pocos días.
