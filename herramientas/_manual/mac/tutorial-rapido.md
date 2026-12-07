# Tutorial rápido de PinDesk para Mac

Cinco minutos para capturar, dejar un pin flotando y guardarlo en un proyecto.

## Para qué sirve

Este recorrido te enseña lo básico de PinDesk en el Mac: dónde vive la app, cómo se hace una captura, cómo se deja flotando encima de las demás ventanas y cómo se guarda en un proyecto para encontrarla después en tus otros aparatos.

> PinDesk para Mac está **en desarrollo** y todavía no tiene descarga pública. Mira [Estado y novedades](estado-y-novedades.md) antes de empezar.

## Cómo se usa

1. **Encuentra PinDesk en la barra de menús.** Al abrir la app aparece su icono arriba a la derecha, junto al reloj. Un clic abre el panel con **Capturar**, **Grabar**, tus **Favoritos**, los pines a la vista y las **Últimas capturas**. Clic derecho (o Ctrl + clic) abre el menú completo.
   (vídeo: clic en el icono de la barra de menús y el panel que se despliega)
2. **Da el permiso de grabación de pantalla.** La primera vez que captures, macOS pide permiso. Si sale el aviso «PinDesk no tiene permiso para capturar la pantalla», pulsa **Abrir Ajustes**, activa PinDesk en **Privacidad y seguridad › Grabación de pantalla y audio del sistema** y vuelve a abrir la app.
   (vídeo: el aviso de permiso y el interruptor de PinDesk en Ajustes del Sistema)
3. **Captura una zona con ⌃⌥X.** La pantalla se oscurece. Arrastra para elegir la zona; la barra de modos te deja cambiar a **Ventana V**, **Pantalla P**, **Scroll S**, **En vivo L** o **Texto T**.
   (vídeo: pulsar ⌃⌥X, arrastrar una zona y ver la barra de modos)
4. **Elige qué hacer con ella.** En la barra de la captura pulsa **Copiar** (o Intro / ⌘C), **Pinear**, **Al chat**, **Texto**, **Guardar** o **Descartar**.
   (vídeo: la barra de acciones bajo la zona elegida)
5. **Déjala flotando con «Pinear».** La captura se queda encima de todas las ventanas. Muévela arrastrando, cambia su opacidad con Mayús u Opción + rueda y usa su barra para **Copiar**, **Anotar** o **Cerrar**.
   (vídeo: un pin flotando encima del navegador mientras se escribe en otra app)
6. **Oculta y recupera tus pines con ⌃2.** Ese atajo muestra u oculta todos los pines de golpe.
   (vídeo: pulsar ⌃2 dos veces)
7. **Guárdala en un proyecto con «Al chat».** Sale un buscador de proyectos: escribe, usa las teclas 1–6 o Intro para el primero. Si no eliges ninguno va a **Mensajes guardados**.
   (vídeo: el selector «Al chat» con su buscador y las teclas 1–6)
8. **Abre tus proyectos.** En el menú de la barra elige **Proyectos…**. Cada proyecto es un chat con tus capturas, notas, documentos y lienzos.
   (vídeo: la ventana de Proyectos con un chat abierto)
9. **Sincroniza con tu PC o tu móvil (opcional).** Menú **Sincronizar…** › **Crear un grupo** o **Unirse a un grupo** con el código del otro aparato. Todo viaja por tu Wi‑Fi, sin servidores.
   (vídeo: unirse a un grupo con el código de diez signos)

## Y después

- Todos los atajos y el menú: [La barra de menús y los atajos](barra-de-menus-y-atajos.md).
- Más formas de capturar: [Capturar](capturar.md).
- Todo lo que hace un pin: [Pines y pin en vivo](pines.md).

## Cómo funciona por dentro

PinDesk para Mac es una app nativa escrita en Swift que usa el mismo núcleo en Rust que la versión de Windows. La captura usa ScreenCaptureKit, la herramienta de Apple para ver la pantalla. Los proyectos se guardan como carpetas normales en tu Mac, con el mismo formato que Windows y Android, y por eso se pueden sincronizar entre ellos.
