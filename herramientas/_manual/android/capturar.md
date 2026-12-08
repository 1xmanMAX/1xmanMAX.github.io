# Capturar la pantalla

Recorta cualquier parte de la pantalla, anótala, cópiala o déjala fija encima de otras apps.

![El menú de la bola flotante: el primer botón, recortar, captura la pantalla](foto:bola-flotante/002)

::: situacion
Ves en una web el horario del autobús: doble toque en la bola, recortas la tabla y la dejas fijada encima mientras escribes a quien vas a ver.
:::

## Cómo se usa

1. Ten la bola flotante en pantalla (ver [Pines y bola flotante](pines-y-bola-flotante.md)).
2. Toca dos veces seguidas la bola. También puedes tocarla una vez y pulsar el botón de recortar del menú, usar el botón **PinDesk** de los ajustes rápidos o el atajo **Capturar** del icono de la app.
3. La primera vez, Android pregunta si dejas a PinDesk capturar la pantalla. Acepta.
4. Arrastra el dedo para recortar la zona que quieres, o toca una vez para quedarte con la pantalla entera.
5. En la barra que aparece, elige qué hacer:
   - **Pin**: la deja flotando encima de todo, en el mismo sitio.
   - **Anotar**: dibuja encima antes de decidir.
   - **Captura larga**: sigue capturando mientras desplazas la pantalla (ver abajo).
   - **Copiar**: la copia al portapapeles para pegarla en otra app.
   - **Leer el texto**: reconoce el texto de la imagen y lo copia (solo si tienes el lector de texto descargado).
   - **Compartir**: la manda a otra app o a un chat de PinDesk.
   - **Cerrar**: la descarta.

## Captura larga

Toca **Captura larga** y desplaza la pantalla despacio con el dedo: PinDesk va cosiendo las partes y te enseña cuántas pantallas lleva. Si vas demasiado rápido te avisa («Vas muy rápido: desplaza más despacio»). Para la captura larga hace falta tener la sesión de captura abierta (modo **Rápido**, ver abajo) y una zona lo bastante alta.

## Modo de captura: Rápido o Discreto

En **Ajustes › Capturar › Modo de captura**:

| Modo | Cómo se comporta |
|---|---|
| **Rápido** | Android pide permiso una vez y las siguientes capturas son instantáneas. Mientras dura, hay una notificación «Sesión de captura activa» con el botón **Detener**, y gasta como una grabación de pantalla. |
| **Discreto** | La sesión se cierra tras cada captura: sin icono fijo ni gasto de batería, pero Android pide permiso cada vez. |

## Leer el texto de una captura (OCR)

En **Ajustes › Capturar › Leer texto (OCR)** puedes descargar **Indra** (26 MB), el lector de texto que funciona en el teléfono, sin red. Con él aparece **Leer el texto** en la captura y **Copiar texto** en los pines de imagen. Opciones:

- **Corregir con el diccionario**: arregla palabras mal leídas.
- **Mi vocabulario**: nombres, siglas o términos que el lector debe preferir (por ejemplo, códigos de normas o nombres de ciudades).
- **Borrar Indra**: libera el espacio.

## La galería de capturas

Toca el mosaico **Capturas** en Funciones (o el atajo **Capturas** del icono). Verás todas tus capturas, la más nueva primero, agrupadas por día.

```escena capturas-galeria
alt: En la galería de Capturas se escribe «luz» en el buscador y queda solo la captura de la factura; se abre, se amplía con doble toque y se toca Texto: sale «Texto extraído» con el importe y la fecha, y el botón «Copiar texto».
pie: La galería busca también por el texto que hay dentro de cada captura. La abres, la amplías y copias su texto sin teclearlo.
```

1. Escribe en **Buscar por nombre, fecha o texto**: encuentra también lo que pone dentro de la captura. ![La galería filtrada por «luz», con la captura de la factura](foto:capturas-galeria/006)
2. Tócala para abrirla. Doble toque para ampliar; desliza de lado para pasar a la siguiente. ![La factura de la luz abierta en el visor, con Compartir, Editar, Texto y Eliminar abajo](foto:capturas-galeria/008)
3. Toca **Texto** para ver el **Texto extraído** y **Copiar texto**. ![La hoja «Texto extraído» con el texto de la factura y el botón Copiar texto](foto:capturas-galeria/014)

- Filtros arriba con su número: **Todas**, **Hoy**, **Esta semana**, **Conservadas**, **Se borran pronto** y, si hay, GIF y vídeos.
- **Elegir todo el día** para seleccionar las de un día de golpe; mantén pulsada una para elegir varias.
- **Conservar** una captura para que no se borre sola, o **Dar 7 días más**.
- El color de cada una avisa de cuánto le queda: gris, naranja (2–3 días), rojo (hoy o mañana) y verde si está conservada.

Las capturas se guardan en la carpeta **Pictures/PixPin** del teléfono, así que la galería del sistema también las ve. En **Ajustes › Capturar › Días hasta borrar** eliges cuántos días se quedan antes de irse a la papelera del teléfono (o **Nunca**).

```escena capturas-visor
alt: En el visor de capturas se desliza el dedo hacia la izquierda y pasa de una captura a la siguiente.
pie: El visor: desliza de lado para pasar de una captura a otra, como en la galería del teléfono, y abajo tienes Compartir, Editar, Texto y Eliminar.
```

## Formato al copiar

En **Ajustes › Capturar › Formato al copiar**: **Tamaño completo (PNG)**, que lo abre cualquier app, o **Comprimida sin pérdida (WebP)**, la misma imagen ocupando cerca de la mitad.

## Lo que Android no deja

- Las apps con contenido protegido (algunas de bancos o de vídeo) salen en negro en la captura.
- No hay atajos de teclado globales para capturar como en el ordenador.

## Sin internet

Capturar, anotar, copiar y pinear funcionan sin conexión. Leer el texto también, una vez descargado Indra.

## Privacidad

Las capturas y su texto se quedan en tu teléfono. El reconocimiento de texto se hace en el aparato; no se manda la imagen a ningún sitio.

::: plegado Cómo funciona por dentro
PinDesk usa la función de proyección de pantalla de Android, la misma que usan las apps de grabar la pantalla. En modo rápido mantiene esa sesión abierta para que cada captura sea instantánea; en modo discreto la abre y la cierra cada vez. La captura larga compara cada fotograma con el anterior para saber cuánto has desplazado y los une sin costuras.
:::
