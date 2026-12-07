# Pin en vivo

Un espejo de una parte de la pantalla, en tiempo real, que además puedes manejar desde lejos.

## Para qué sirve

Para vigilar algo sin tenerlo delante: una descarga, un chat, una gráfica que se actualiza o la cámara de una videollamada. El pin en vivo copia esa zona al momento y se queda flotando encima de todo mientras trabajas en otra cosa.

## Cómo se usa

1. Mantén `Alt` y arrastra con el botón **central** del ratón sobre la zona que quieres vigilar. También puedes abrir la captura (`Ctrl` + `Alt` + `X`) y elegir **Pin en vivo** (`L`).
2. Sale un pin con la etiqueta **EN VIVO** que repite esa zona al instante.
3. Colócalo donde te venga bien y ajusta su tamaño con la rueda.
4. Para cerrarlo, usa su barra o el menú del clic derecho.
   (vídeo: Alt + arrastrar con el botón central sobre una barra de progreso y llevar el pin a otra pantalla)
   (captura: un pin en vivo con la etiqueta «EN VIVO» y el recuadro de la zona original)

## Manejarlo a distancia

Haz clic dentro del pin en vivo y el clic llega al punto exacto de la ventana original. Arrastrar también se reenvía. Así puedes pulsar un botón o mover algo de la zona vigilada sin ir hasta ella. Para mover el pin cuando está en este modo, usa `Ctrl` + arrastrar.

Dentro del pin, `Ctrl` + rueda acerca la imagen.

## El recuadro de la zona

Alrededor de la zona original sale un recuadro fino para que sepas de dónde sale la imagen. Ese recuadro **no aparece en ninguna captura**, ni en la del pin ni en las tuyas, y el ratón lo atraviesa. Se oculta con el pin (`Ctrl` + `2`) y desaparece al cerrarlo.

## Sin internet

Funciona sin conexión.

## Privacidad

La imagen solo se pinta en tu pantalla: no se graba ni se guarda en ningún sitio.

## Cómo funciona por dentro

PinDesk pide a Windows los fotogramas de esa zona y el pin solo se repinta cuando llega uno nuevo, así una zona quieta casi no gasta nada. No hay un temporizador que copie la pantalla cada poco: es Windows quien avisa cuando algo cambia. Al hacer clic en el pin, PinDesk calcula a qué punto de la zona corresponde (teniendo en cuenta el tamaño y el zoom del pin) y envía allí el clic.
