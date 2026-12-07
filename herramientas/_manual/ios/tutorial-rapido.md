# Tutorial rápido de PinDesk para iPhone y iPad

Cinco minutos para crear un chat, capturar algo y unir el aparato a tu grupo.

## Para qué sirve

Este recorrido enseña lo básico de PinDesk en iPhone y iPad: la pantalla principal, cómo guardar una foto o un documento escaneado en un proyecto, cómo anotarlo y cómo sincronizarlo con tu PC, tu Mac o tu móvil Android.

> PinDesk para iPhone y iPad está **en desarrollo**: no está en la App Store ni en TestFlight. Lee [Estado y novedades](estado-y-novedades.md) antes de empezar.

## Cómo se usa

1. **Mira la pantalla principal.** Arriba está el interruptor **Chat · Funciones**, la lupa, Ajustes y Sincronizar; abajo, en el centro, el botón **+**. En el iPad hay dos columnas: la lista a la izquierda y lo abierto a la derecha. En el iPhone se abre una cosa encima de otra, con **‹** para volver.
   (vídeo: la pantalla principal en iPhone y en iPad, lado a lado)
2. **Crea un chat.** Pulsa **+**, elige **Chat normal** («Solo tú y tus aparatos»), escribe su **Nombre** y pulsa **Crear**.
   (vídeo: crear el chat «Obra Rosales»)
3. **Captura algo.** Pulsa **+** › **Capturar** para abrir la hoja de capturar: **Hacer foto**, **Escanear documento**, **Desde Fotos**, **Pegar** o **Capturar PinDesk**. iOS no deja capturar otras apps, así que PinDesk captura con la cámara, el escáner o lo que ya tengas.
   (vídeo: escanear una hoja y verla en el editor de captura)
4. **Anótala y guárdala.** En el editor de captura dibuja encima, recorta con **Recortar** y pulsa **Al chat** para mandarla a tu proyecto.
5. **Escribe una nota.** En el chat escribe en la caja y envíala; con el clip adjuntas lienzos, archivos, tareas o tablas.
6. **Dibuja con el dedo o el Apple Pencil.** Adjunta un **Lienzo** y dibuja; en el iPhone el dedo pinta sin activar nada.
   (vídeo: dibujar un croquis con el Apple Pencil)
7. **Únete a tu grupo.** Pulsa Sincronizar y luego **Escanear el QR** del código del grupo que enseña tu PC, tu Mac o tu móvil (o escribe el código de diez signos). Deja PinDesk abierto mientras sincroniza.
   (vídeo: escanear el QR del grupo desde el iPhone)

## Y después

- La pantalla principal y Funciones: [Pantalla principal y Funciones](pantalla-principal.md).
- Todas las formas de capturar: [Capturar](capturar.md).
- Widgets, Siri, Compartir y Safari: [Widgets, Siri, Compartir y Safari](widgets-siri-y-compartir.md).

## Cómo funciona por dentro

La app es una sola para iPhone y iPad, escrita en Swift sobre el mismo núcleo en Rust que el Mac y Windows. Por eso los proyectos tienen el mismo formato en todos los aparatos y se sincronizan entre ellos por la Wi‑Fi. Lo que iOS no permite (capturar otras apps, dejar ventanas flotando encima de otras apps) se resuelve dentro de PinDesk.
