# Grabar la pantalla y las clases

Graba un vídeo de la pantalla con ⌃⌥R, o una clase o reunión con su audio, capturas y transcripción.

## Para qué sirve

**Grabar pantalla** hace un vídeo corto de una zona para enseñar algo. **Grabar clase o reunión** está pensado para estudiar: graba el sonido durante toda la sesión, te deja hacer capturas con un clic y luego lo junta todo para repasarlo.

## Cómo se usa: grabar la pantalla

1. Pulsa **⌃⌥R** (o **Grabar pantalla** en el menú).
2. Elige la zona; arrastra el borde para moverla o estirarla.
3. Activa **Micrófono** o **Sonido del Mac** si los quieres y pulsa **Grabar ↩**.
   (vídeo: elegir zona, activar el micrófono y grabar)
4. **Pausar** deja fuera lo de la pausa; **Seguir grabando** continúa.
5. **Parar ↩** (o ⌃⌥R otra vez) termina.
6. En **Revisar la grabación** puedes recortar (**Empezar aquí (I)**, **Acabar aquí (O)**, **Dividir aquí (S)**), cambiar la velocidad, poner zoom y elegir el formato. Luego **Guardar** (a la carpeta de capturas), **Guardar…**, **Copiar** o **Descartar**.

## Cómo se usa: grabar una clase o reunión

1. Elige **Grabar clase o reunión…** en el menú.
2. Elige el **Micrófono**, el **Sonido del equipo (Meet, Zoom…)** o los dos, el proyecto donde se guardará y, si quieres, una lista de **Temas**.
3. Pulsa **Empezar a grabar** (o **Empezar grabando la pantalla**).
   (vídeo: la ventanita flotante de la clase con el reloj y el botón Captura)
4. Durante la clase, **Captura** guarda la pantalla en ese minuto; mantenerlo pulsado te deja elegir una zona. **Pantalla** graba un clip de vídeo.
5. Clic en el reloj pausa; mantenerlo pulsado termina.
6. Al acabar puedes pasar el audio a texto o **Dejarlo sin texto**, y **Abrir para estudiar**.

## Estudiar la clase

**Estudiar la clase** muestra el audio, la transcripción y las capturas sincronizados: el texto y las capturas siguen a lo que suena.

- Espacio reproduce, ←/→ saltan 5 s y **J**/**L** 10 s.
- **Marcador (M)** apunta algo en ese minuto.
- **Anotar (A)** sobre una captura.
- **Memoria de la clase** hace un resumen con sus minutos y apuntes en PDF, que llegan al chat.
- **Repasar en voz alta**: explicas la clase de viva voz y Jev (un asistente de IA que se configura con su clave en **Ajustes… › Asistente**) marca qué puntos clave cubres.

### Temas con Jev

Si eliges una lista de tareas como agenda, Jev cuenta los minutos de cada tema durante la reunión y avisa del olvidado.

## Sin internet

La grabación funciona sin conexión, y la transcripción también: se hace en el propio Mac con el reconocimiento de voz de Apple. Si el Mac no tiene reconocedor local para el idioma, PinDesk lo dice y no manda el audio a ningún servidor. La **Memoria de la clase**, **Repasar en voz alta** y los temas con Jev sí necesitan internet y el asistente (ver [Asistente](asistente.md)).

## Privacidad

Las grabaciones se guardan en tu Mac, dentro del proyecto elegido. Grabar el sonido de otras personas puede requerir su permiso: pídeselo.

## Cómo funciona por dentro

El vídeo de la pantalla se graba con ScreenCaptureKit y se escribe en MP4 con AVFoundation. En una clase, el audio va siempre por un lado y las capturas se guardan con su minuto, de modo que al estudiar se pueden poner en el sitio justo de la transcripción.
