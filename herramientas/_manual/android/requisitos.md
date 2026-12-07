# Requisitos

Qué teléfono necesitas, qué permisos pide PinDesk y para qué, y qué funciones usan internet.

## Para qué sirve

Antes de instalar, esta página te dice si tu teléfono sirve y qué esperar: cuánto ocupa la app, qué te pedirá y qué funciona sin conexión. También explica las dos versiones de PinDesk para Android: la completa (APK) y la de Google Play.

## Cómo se usa

1. Comprueba la versión de Android de tu teléfono en **Ajustes del teléfono › Información del teléfono**. Necesitas **Android 10 o superior**.
2. Asegúrate de tener unos 150 MB libres (la app ocupa unos 55 MB al descargarla y algo más instalada).
3. Instala PinDesk como se explica en [Instalar y primer arranque](instalar-y-primer-arranque.md).
4. Concede cada permiso cuando lo necesites, no antes. La tabla de abajo dice para qué es cada uno. (captura: la pantalla de permisos de PinDesk en los ajustes del teléfono)
5. Para ver qué versión tienes, abre **Ajustes** en PinDesk y busca la tarjeta **Versión**: dice el número y la edición (completa o restringida). (captura: la tarjeta Versión en los Ajustes de PinDesk)

## El teléfono

| Requisito | Detalle |
|---|---|
| Sistema | **Android 10** o superior. |
| Procesador | 64 bits (arm64) o 32 bits (ARMv7). En teléfonos de 32 bits, el motor de voz Whisper no carga; usa Vosk o el reconocedor del sistema. |
| Tamaño del APK | Unos **55 MB**. |
| Espacio extra opcional | Los modelos de voz (unos 40 MB el de Vosk) y el lector de texto Indra (26 MB) se descargan aparte, solo si los pides. |
| Pantalla | Funciona en teléfono y tableta. En tableta, la lista y el chat se ven lado a lado. |

## Permisos y para qué

PinDesk no pide nada al instalarse: cada permiso se pide cuando usas la función que lo necesita.

| Permiso | Para qué lo usa PinDesk |
|---|---|
| **Mostrar sobre otras apps** | Los pines flotantes, la bola y las tarjetas de recordatorio encima de otras apps. Se concede desde Ajustes, nunca al instalar. |
| **Capturar la pantalla** (Android lo pregunta) | Hacer capturas y grabar la pantalla en una reunión. |
| **Micrófono** | Notas de voz, grabar clases y reuniones, dictar, la llamada con IA y los subtítulos en vivo. |
| **Cámara** | Fotos desde el chat y el menú rápido, la reunión presencial y ver el croquis 3D sobre la cámara. |
| **Ubicación** (precisa o aproximada) | Solo al tocar **Mi posición** en un plano georreferenciado, y solo con la app abierta. PinDesk no usa la ubicación en segundo plano. |
| **Notificaciones** | La barra fija de PinDesk, los recordatorios, el avance de las grabaciones y las descargas. |
| **Alarmas y recordatorios** | Que los recordatorios suenen a la hora exacta. Sin él, suenan con algún minuto de retraso; PinDesk te lo ofrece al poner un recordatorio. |
| **Notificaciones a pantalla completa** | Que un recordatorio con llamada suene a pantalla completa, como un despertador. Si no está, llega como notificación normal. |
| **Excluir del ahorro de batería** | Que el sistema no cierre PinDesk y desaparezcan los pines. |
| **Red y Wi‑Fi** | Sincronizar con tus aparatos por la Wi‑Fi de casa y encontrarlos en la red. |
| **Iniciar al encender** | Volver a programar los recordatorios después de reiniciar el teléfono. |
| **Vibración** | Las tarjetas de aviso que vibran. |
| **Instalar apps** (solo versión completa) | Instalar las actualizaciones descargadas como APK. |
| **Servicio de accesibilidad** (solo versión completa, opcional) | Únicamente para notar la combinación de botones de volumen que abre el [menú rápido](widgets-y-menu-rapido.md). No lee la pantalla ni lo que escribes. Se enciende a mano. |

PinDesk **no** pide acceso a todos tus archivos: los archivos llegan por el selector del sistema o por **Compartir**. Tampoco pide la lista de apps instaladas.

## Versión completa y versión de Google Play

PinDesk para Android existe en dos ediciones. Las funciones son las mismas; cambian algunos detalles que exige Google Play:

| | Versión completa (APK) | Versión de Google Play |
|---|---|---|
| Actualizar | La barra **Actualización disponible** descarga e instala el APK | La barra abre la ficha de PinDesk en Google Play |
| Un APK recibido en un chat | Se puede instalar | Se comparte o se guarda en Archivos para instalarlo desde ahí («Esta versión de PinDesk no instala apps…») |
| Menú rápido con los botones de volumen | Disponible (con el servicio de accesibilidad) | No está; el menú rápido se abre desde los ajustes rápidos, la notificación o un atajo del escritorio |
| Recordatorios a la hora exacta | Concedido de fábrica en Android 13 o superior | Lo concedes tú en **Alarmas y recordatorios** (PinDesk te lo ofrece) |
| Funciones | Todas, sin cuenta | Todas, sin cuenta |

## Qué necesita internet

Casi todo PinDesk funciona sin conexión. Esto es lo que sí usa la red, y solo cuando tú lo pides:

| Función | Qué sale del teléfono |
|---|---|
| Iniciar sesión (opcional) | Tu correo al servicio de PinDesk. |
| [Asistente de IA](asistente-ia.md) | Tu pregunta y lo que adjuntes, al servicio de PinDesk o al proveedor de IA con tu propia clave. |
| Resumir o preguntar a una clase grabada | El texto de la clase (nunca el audio). |
| Voz en la nube (dictado en vivo, llamada con IA) | El audio de lo que dices. Sin red, se usa el reconocedor del teléfono. |
| El asistente buscando en la web | Lo que busca y las páginas que lee, si activas la web del asistente. |
| Comunidad | Lo que publicas, y bajar lo que publica la gente. |
| Voces de Microsoft para leer en voz alta (opcional) | El texto que se lee. Sin ellas, se lee con la voz del teléfono, sin red. |
| Compartir por enlace | El archivo que eliges, a un servicio de enlaces temporales. |
| Bajar modelos de voz, el lector de texto o Python | Nada tuyo: solo se descargan los archivos. |
| Chats compartidos en la nube | Lo de esos chats, a la nube que configuras tú. |
| Avisos y versión nueva | Nada tuyo: solo se pide la lista. |

Lo que **no** sale nunca: el texto de las capturas (OCR), las transcripciones hechas en el teléfono, tu posición en un plano, y la sincronización entre tus aparatos, que va directa por tu Wi‑Fi.

Las funciones que dependen del servicio de PinDesk (iniciar sesión, el asistente sin clave propia, los resúmenes de clase, la voz en la nube, publicar en la comunidad) necesitan que ese servicio esté disponible; si no lo está, PinDesk te lo dice al usarlas y el resto sigue funcionando.

## Sin internet

Sin conexión funcionan los chats, todos los visores, el dibujo, las tareas, los recordatorios, el horario, las grabaciones, la voz a texto en el teléfono (con el modelo ya descargado) y la sincronización por Wi‑Fi local.

## Privacidad

PinDesk no lleva anuncios ni analíticas. En **Ajustes › Privacidad y datos** tienes la lista completa de qué sale del teléfono y adónde, el enlace a la política de privacidad, un botón para reportar lo que escriba la IA y **Borrar todos mis datos**.

## Cómo funciona por dentro

La edición se decide al compilar la app: la de Google Play quita del paquete el permiso de instalar apps, el de alarmas exactas automáticas y el servicio de accesibilidad, y cambia la forma de actualizar. El resto del código es el mismo. Los modelos de voz y de lectura de texto no van dentro del APK para que pese menos: se descargan una vez y luego funcionan sin red.
