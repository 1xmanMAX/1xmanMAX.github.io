# Tareas y horario de clases

Tareas de todos tus proyectos en un tablero, con avisos, y un horario de clases que te llama antes de cada una.

## Para qué sirve

**Tareas** junta en una ventana las listas de todos tus chats, con urgencia, etiquetas, subtareas y recordatorios. **Horario** organiza tu semana de clases: PinDesk te avisa antes de cada clase y te deja una nota de voz preparada para ella.

## Cómo se usa: tareas

1. Abre **Tareas…** en el menú de la barra.
2. Escribe en la caja de arriba y pulsa **Apuntar** (o Intro). Va al **Inbox**, desde donde la pasas a su lista o asignatura. Puedes escribir «urgente», «#etiqueta» o «recordar a las 5».
   (vídeo: apuntar «llamar al cliente urgente #obra» y verla en el tablero)
3. Cambia entre las vistas **Kanban** y **Horario**.
4. Con clic derecho sobre una tarea: **Corregir (F2)**, **Añadir subtarea**, **Pinear en la pantalla**, **Recordármelo**, **Cómo avisa**, **Mover a…** y **Borrar** (con **Deshacer (⌘Z)**).
5. Márcala hecha con su casilla; las hechas se agrupan en **Hechas**.

Las tareas se ordenan por fecha: **Hoy**, **Esta semana**, **Este mes**, **Más de un mes** y **Sin fecha**, con urgencia **Urgente** o **Muy urgente**.

## Cómo se usa: horario de clases

1. Abre **Horario de clases…** en el menú de la barra.
2. En **Asignaturas** escribe una nueva («Nueva asignatura (@aula opcional)») y pulsa **Añadir la asignatura**.
3. Arrástrala a la semana para poner una clase.
   (vídeo: arrastrar «Cálculo @A12» al martes a las 10)
4. **Editar…** una clase cambia nombre, aula, **Nota para la voz** (lo que lee la llamada) y **Avisar (minutos antes)**.
5. **Abrir en Tareas** muestra las tareas de esa asignatura.

### Nota de voz para la próxima clase

**Nota de voz para la próxima clase** (en el menú de la barra) graba algo que quieres recordar y lo deja guardado para la siguiente clase de esa asignatura.

## Sin internet

Tareas y horario funcionan sin conexión; los avisos los da el propio Mac.

## Cómo funciona por dentro

Cada lista de tareas vive dentro de su proyecto; la ventana Tareas las lee todas a la vez a través del núcleo en Rust. Las tareas se sincronizan al instante con tus otros aparatos del grupo, sin esperar a la vuelta completa. Los avisos usan las notificaciones de macOS.
