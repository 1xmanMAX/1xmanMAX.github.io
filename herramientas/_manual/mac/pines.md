# Pines y pin en vivo

Imágenes, documentos y pequeñas herramientas que flotan encima de todas las ventanas.

## Para qué sirve

Un pin es una ventana sin bordes que se queda siempre encima: una captura para copiar algo a mano, un PDF de referencia, una lista de tareas o un cronómetro. El **pin en vivo** va más allá: muestra en directo una zona de la pantalla, como un espejo pequeño.

## Cómo se usa

1. Captura con **⌃⌥X** y pulsa **Pinear**, o usa **Pinear desde el portapapeles** o **Pinear lo elegido en el Finder**.
2. Mueve el pin arrastrándolo; al soltarlo cerca de otro aparecen guías azules y se imanta.
3. Cambia la opacidad con Mayús u Opción + rueda del ratón.
4. Usa su barra: **Copiar**, **Anotar**, **Más** y **Cerrar**. En un PDF, **Página anterior** y **Página siguiente**; en un vídeo, **Reproducir o pausar** y **Sonido**.
   (vídeo: un pin con su barra, moviéndolo y bajando la opacidad)
5. Pulsa **⌃2** para ocultar o mostrar todos los pines a la vez.

## El menú del pin

Con clic derecho: **Copiar**, **Guardar como…**, **Compartir…**, **Anotar**, **Guardar en «Mensajes guardados»**, **Tamaño original**, **Opacidad**, **Grupo**, **Siempre encima**, **Ocultar**, **Sacar texto**, **Modo texto**, **Copiar todo el texto**, **Dejar pasar el clic** y **Cerrar**.

En **Vista** están **Tamaño real**, **Ajustar a la pantalla**, **Rellenar la pantalla**, girar y voltear, y filtros como **Gris**, **Invertir colores**, **Más brillo**, **Menos brillo** y **Negativo**, con **Restaurar el original**.

### Anotar un pin

**Anotar** trae **Lápiz**, **Flecha**, **Rectángulo**, **Texto** y **Marcador**, en rojo, amarillo, azul, verde o blanco. Sobre el texto reconocido también puedes **Resaltar**, **Subrayar**, **Tachar** o **Tapar**. Al terminar pulsa **Listo**, o **Fijar en la imagen** para que quede pegado a la foto.

### Modo texto

**Modo texto** deja seleccionar el texto de la imagen con el ratón: ⌘C copia lo elegido y ⇧C copia todo.

## Pin en vivo

1. Elige **Pin en vivo…** en el menú de la barra, o pulsa **L** mientras eliges una zona al capturar.
2. La zona elegida se ve en directo dentro del pin; un recuadro azul marca en la pantalla qué se está mirando.
3. Doble clic lo pausa; **Congelar** lo deja quieto.
4. **Manejar la zona** te deja hacer clic en la zona original a través del pin (necesita el permiso de Accesibilidad).
   (vídeo: un pin en vivo de un vídeo mientras se trabaja en otra ventana)

**Ventana encima (pin en vivo)** hace lo mismo con una ventana entera.

## Pines de herramienta

En **Nuevo pin**: **Nota**, **Tareas**, **Contador**, **Ruleta**, **Gastos**, **Cronómetro**, **Temporizador** y **Alarma**, y los widgets de lista de tareas, **Hoy** y **Próxima clase**.

## Pines abiertos

**Pines abiertos…** lista todos tus pines, con buscador y grupos de colores (Rojo, Naranja, Ámbar, Verde, Cian, Azul, Violeta, Rosa). Desde ahí puedes **Mostrar todos**, **Ocultar todos** o **Cerrar todos**, con **Deshacer**.

## Sin internet

Los pines funcionan sin conexión.

## Cómo funciona por dentro

Cada pin es un panel flotante de macOS sin bordes, siempre encima. El pin en vivo pide a ScreenCaptureKit solo la zona elegida y la pinta directamente: unos 30 fotogramas por segundo cuando cambia algo y solo 2 cuando la zona está quieta, para gastar poca batería. Las mini‑herramientas guardan sus datos con el mismo formato que Windows y Android.
