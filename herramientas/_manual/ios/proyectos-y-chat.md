# Proyectos y chat

Cada proyecto es un chat con tus notas, fotos, archivos, lienzos, tareas y notas de voz.

## Para qué sirve

PinDesk ordena tu trabajo como conversaciones contigo mismo: la obra, la asignatura o el cliente tienen su chat, con todo en orden de fecha, buscador y sincronización con tus otros aparatos.

## Cómo se usa

1. En la pantalla principal pulsa **+** › **Chat normal**, escribe el **Nombre** y pulsa **Crear**.
2. Escribe en la caja y envía.
3. Pulsa el clip para adjuntar: **Foto o vídeo**, **Archivo**, **Lienzo**, **Nota**, **Lista de tareas**, **Tabla**, **Cámara**, **Proyecto entero**, **Figura**, **Levantamiento** y, en **Más**, contador, ruleta, gastos, cronómetro, temporizador y alarma.
   (vídeo: adjuntar un PDF y una lista de tareas a un chat)
4. Pulsa **Grabar una nota de voz** y luego ■ para mandarla, o usa **Dictar en la caja**.
5. Mantén pulsado un mensaje para ver sus opciones: responder, copiar, pinear, reenviar, compartir, fijar arriba, recordármelo, **Enviar a Anki** y borrar.

## Detalles

### Mensajes guardados

El chat donde va lo que mandas sin elegir proyecto.

### Notas que calculan

Una nota que empieza por `=` muestra su resultado debajo.

### Enviar a Anki

Convierte una nota, una foto o una clase grabada en tarjetas de Anki (una por línea como «pregunta :: respuesta», o «P: …» y «R: …», o con huecos `{{c1::así}}`). En iPhone y iPad no hay conexión directa con Anki, así que PinDesk prepara el archivo para importar y te deja compartirlo a AnkiMobile, a tu Mac o PC por AirDrop, o a Archivos.

### Editar en otra app

**Editar en otra aplicación** abre el archivo en otra app; al guardar allí, el cambio vuelve al chat.

## Sin internet

El chat funciona sin conexión y se sincroniza cuando tus aparatos coinciden en la Wi‑Fi.

## Privacidad

Los proyectos se guardan dentro de PinDesk en tu aparato y solo viajan a tus aparatos del grupo.

## Cómo funciona por dentro

Cada proyecto es una carpeta con archivos de texto y sus adjuntos, en el mismo formato que Windows, Mac y Android. El núcleo en Rust lee el chat por páginas para que abra rápido aunque tenga miles de mensajes.
