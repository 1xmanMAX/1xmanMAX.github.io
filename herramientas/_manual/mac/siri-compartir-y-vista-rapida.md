# Siri, Atajos, Compartir y Vista Rápida

PinDesk desde Siri y la app Atajos, desde el menú Compartir de otras apps y en la vista previa del Finder.

## Para qué sirve

Para usar PinDesk sin abrirlo: dictarle una nota a Siri, montar un atajo que capture y mande al móvil, enviar una página de Safari a un proyecto o ver un dibujo de PinDesk pulsando la barra espaciadora en el Finder.

## Cómo se usa: Siri y Atajos

1. Abre la app **Atajos** del Mac y busca **PinDesk**.
2. Añade una de sus acciones a un atajo, o díselas a Siri.
   (vídeo: crear un atajo con «Nueva nota en proyecto» y lanzarlo con Siri)

Las acciones disponibles:

- **Capturar zona**: elige una zona para copiarla, dejarla flotando o mandarla a un proyecto.
- **Nueva nota en proyecto**: escribe una nota al final de un proyecto.
- **Nueva tarea**: sin proyecto va al Inbox de Mensajes guardados; con proyecto, a su última lista.
- **Nuevo lienzo**: crea un lienzo en un proyecto y lo abre.
- **Grabar nota de voz**: saca el micrófono flotante; otro toque la guarda.
- **Abrir proyecto**.
- **Buscar en PinDesk**: busca en proyectos, notas, tareas y momentos y te dice lo encontrado.
- **Sincronizar ahora** con tus aparatos del grupo en la Wi‑Fi.
- **Mandar al móvil**: manda ficheros a tus aparatos del grupo (las imágenes a su lienzo, lo demás a su chat).

## Cómo se usa: Compartir

1. En cualquier app (Safari, Finder, Fotos…), pulsa **Compartir** y elige **PinDesk**.
2. En «Mandar a un proyecto de PinDesk» elige el proyecto y pulsa **Enviar**.
   (vídeo: compartir una página de Safari a un proyecto)

Antes hay que haber abierto PinDesk una vez en ese Mac.

## Cómo se usa: Vista Rápida

En el Finder, selecciona un archivo de PinDesk y pulsa la barra espaciadora. Se ve el dibujo sin abrir la app. Funciona con proyectos `.pindesk` y `.pixpin`, dibujos `.pixpin2d` y lienzos `.excalidraw`.
(captura: la vista previa de un lienzo en el Finder)

Las fotos pegadas dentro del lienzo salen como un hueco gris en la vista previa.

## Sin internet

Todo funciona sin conexión, salvo lo que tú le pidas que necesite red (por ejemplo, sincronizar).

## Cómo funciona por dentro

Las acciones de Siri y Atajos son «App Intents», el sistema de Apple para que otras apps usen las funciones de una app. Compartir y Vista Rápida son extensiones que viajan dentro de `PinDesk.app`; la vista previa pide al mismo núcleo en Rust que lea el dibujo y lo pinta con el mismo pintor que la app.
