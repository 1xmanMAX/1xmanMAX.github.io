# Pines y bola flotante

Deja imágenes, textos, notas, PDF y mini-apps flotando encima de cualquier app.

## Para qué sirve

Un **pin** es una ventanita que se queda encima de lo que estés usando: la foto de un horario mientras rellenas un formulario, una lista de materiales mientras hablas con el proveedor, un plano mientras hablas por teléfono. La **bola flotante** es el mando de todo esto: está siempre a mano en el borde de la pantalla.

## Cómo se usa

1. Concede **Mostrar sobre otras apps** y pulsa **Comenzar** en **Ajustes** (ver [Instalar y primer arranque](instalar-y-primer-arranque.md)). Aparece la bola en el borde.
2. Copia algo en cualquier app (un texto, un color en hexadecimal, una imagen o un archivo).
3. Toca la bola y pulsa el botón de la chincheta (**pinear lo copiado**). El contenido aparece como pin. (vídeo: copiar un texto en el navegador y pinearlo desde la bola, 6–8 s)
4. Arrastra el pin para moverlo, pellízcalo para cambiar su tamaño y desliza dos dedos arriba o abajo para hacerlo más o menos transparente. (captura: un pin de imagen encima de otra app)
5. Mantén pulsado el pin para ver su barra: editar, más opciones y cerrar.

## La bola flotante

| Gesto en la bola | Qué hace |
|---|---|
| Un toque | Abre su menú |
| Doble toque | Captura la pantalla |
| Mantener pulsada | Oculta o vuelve a mostrar todos los pines |
| Arrastrar | La mueve; al soltarla se pega al borde más cercano |

El menú de la bola tiene siete botones, de izquierda a derecha:

1. **Capturar** (recortar): ver [Capturar la pantalla](capturar.md).
2. **Capa** (dibujar encima de la pantalla): anota sobre lo que estés viendo sin capturar nada; se abre y se cierra desde el mismo botón.
3. **Grabar nota de voz**: una tarjetita con el micrófono que graba encima de otra app.
4. **Lección**: apunta algo que acabas de aprender sin salir de lo que hacías. Ver [Lecciones](timeline-y-lecciones.md).
5. **Pinear lo copiado** (chincheta).
6. **Ocultar los pines** (ojo tachado).
7. **Lista de pines**: todos los pines abiertos, los guardados y los cerrados recientemente.

La lista de pines es también la salida de emergencia: si dejaste un pin con los toques atravesándolo y ya no responde, desde ahí lo recuperas.

## Gestos sobre un pin

| Gesto | Qué hace |
|---|---|
| Arrastrar con un dedo | Mover. Soltarlo sobre la bola lo encoge en una burbuja. |
| Pellizcar | Cambiar el tamaño (y girar) |
| Dos dedos arriba o abajo | Transparencia |
| Un toque | Copia el texto o el color, o abre el archivo |
| Doble toque | Encoge el pin en una burbuja, o lo devuelve |
| Doble toque con dos dedos | Empezar a dibujar encima |
| Mantener pulsado | La barra del pin |

### La barra del pin

Lleva la acción principal de cada tipo (en una imagen, dibujar; en una nota, **Editar el texto**; en un PDF, abrirlo), el botón **Más opciones** y **Cerrar**. En **Más** están, según el tipo: **Permitir toques a través** (el pin deja pasar los toques a la app de debajo; para volver, usa el botón de su esquina), **Modo ventana: mover la imagen dentro**, **Edición avanzada**, **Copiar texto** (con el lector de texto descargado) y **Pegatina**.

Qué herramientas salen en la barra del pin se elige en **Ajustes › Dibujar › Barra del pin**.

## Palabras mágicas: mini-apps flotantes

Si pineas una palabra sola de esta lista, en lugar de un pin de texto se abre una herramienta:

| Palabras de fábrica | Herramienta |
|---|---|
| time, timer, pomodoro, temporizador | Temporizador |
| crono, cronometro, cronómetro, stopwatch | Cronómetro |
| todo, checklist, tareas | Lista de tareas |
| count, contador | Contador |
| gastos, cuentas, money | Cuentas (gastos con su total) |
| board, pizarra | Pizarra |
| ruleta, roulette, choose, sorteo, sortear, elegir | Ruleta para sortear |
| canvas, lienzo, excalidraw | Lienzo |

Puedes cambiarlas en **Ajustes › Pinear › Palabras mágicas** (separadas por comas, sin espacios) o volver con **Volver a las de fábrica**.

## Qué se puede pinear

Imágenes y capturas, textos, colores (copiar un código como #6965DB crea una muestra de color), archivos (PDF y otros), tablas copiadas, notas de voz, dibujos y mini-apps. Desde un chat, cualquier mensaje tiene **Pinear** en su menú.

## La barra fija de PinDesk

Con el permiso de notificaciones, PinDesk deja una notificación fija «PinDesk activo» con botones de **Capturar**, **Pin** y **Menú** (el [menú rápido](widgets-y-menu-rapido.md)). Mantiene la app viva para que los pines no desaparezcan.

## Si los pines desaparecen

Algunos fabricantes cierran las apps en segundo plano. Concede **Excluir de ahorro de batería** en **Ajustes › Permisos** y, en teléfonos Huawei, activa también PinDesk en la gestión de ventanas flotantes del sistema.

## Sin internet

Todo funciona sin conexión.

## Privacidad

Pinear lee el portapapeles **solo cuando tú tocas el botón**, nunca de fondo. Los pines se guardan en tu teléfono.

## Cómo funciona por dentro

Cada pin es una ventana independiente que Android dibuja encima de las demás apps gracias al permiso de mostrarse sobre otras apps. Un servicio en primer plano las mantiene vivas aunque cierres PinDesk. Al pinear, PinDesk se pone un instante en primer plano para poder leer el portapapeles (Android solo lo permite así) y decide si lo copiado es texto, color, imagen, archivo o tabla.
