# Ajustes

Todo lo que puedes cambiar de PinDesk, sección por sección.

## Para qué sirve

En Ajustes decides cómo arranca PinDesk, cómo se captura, qué atajos usas, con qué motor se pasa la voz a texto, quién contesta en el Asistente y cómo se ve todo. Cada sección tiene un botón para volver a sus valores de fábrica.

## Cómo se usa

1. Abre **Ajustes** desde el clic derecho en el icono de la bandeja o desde el chat.
2. Elige una sección a la izquierda, o escribe en **Buscar un ajuste…** para encontrarlo en todas a la vez.
3. Cambia lo que quieras. Un punto junto a un ajuste indica que es distinto del valor de fábrica.
4. Cierra con **Listo** o `Esc`: se guarda al cerrar. **Deshacer** revierte el último cambio y **Restablecer** devuelve la sección a como venía.
   (vídeo: buscar «retardo» en Ajustes y cambiar la cuenta atrás de la captura)
   (captura: la ventana de Ajustes con la lista de secciones y el buscador)

## Las secciones

### General

Cómo arranca PinDesk y qué hace con los PDF del chat.

- **Al arrancar**: que arranque con Windows y se quede en la bandeja (no en la versión portátil), y el **idioma** (vale desde el próximo arranque).
- **Ventanas**: **Escala de la interfaz** (también con `Ctrl` + `+`, `-` y `0` en el chat) y **Grupos de ventanas**.
- **Rendimiento**: **Ahorro de energía**, qué gama es tu equipo, cada optimización por su nombre y **Recomendado para este equipo**.
- **Documentos PDF**: aligerar los PDF que entran al chat.
- **Funciones que uso**: elige qué funciones ves y con qué pantalla se abre PinDesk. Ocultar una función no borra nada.
- **Privacidad y datos**: la política de privacidad, **Lo que sale de este PC y adónde** y dónde están **Tus datos**.

### Cuenta

Iniciar sesión (opcional) y las **Actualizaciones**. Ver [Cuenta](cuenta.md).

### Captura

**Al capturar** (retardo, formato del color, alto máximo con scroll), **Reconocer texto (OCR)**, **Grabar GIF**, **Guardar y limpiar** (carpeta de las capturas, días hasta borrar), **La pila de capturas**, **Programas ignorados** y **Regiones guardadas**.

### Pinear

**Palabras mágicas** que se convierten en herramienta al pinearlas, y qué pasa con los pines **Al abrir PinDesk**.

### Tareas

**Palabras de urgencia** y **Avisos de las tareas**.

### Lienzo y herramientas

**Imán**, **Guías de alineación al mover**, **Trazo a mano** y qué herramientas salen en la barra de cada sitio.

### Voz y transcripción

El motor para pasar a texto (**Whisper base** o **Qwen3-ASR**), el **Motor de voz** (gama alta o baja), el segundo idioma de las notas y la **Llamada con IA · el oído**, con **Probar el micrófono**.

### Asistente

**Quién contesta** (Claude o DeepSeek), **Claves de API**, **Tus documentos y la nube**, **Agente en todas las pantallas**, **Herramientas del asistente**, **Conexiones del asistente**, **Automatizaciones** y **Conectores**. Ver [Asistente](asistente.md).

### Atajos

Pulsa una caja y luego la combinación. `Supr` la deja sin atajo; `Esc` cancela. Ver [Atajos y gestos](atajos-y-gestos.md).

### Sincronizar

**Dejarse encontrar** y **Lo mío manda**. Ver [Sincronizar](sincronizar.md).

### Apps predeterminadas

**Vista rápida con la barra espaciadora**, **Ofrecer PinDesk para sus formatos**, **Hacer PinDesk la app predeterminada…** y la lista de formatos. Ver [Abrir archivos](abrir-archivos.md).

### Integraciones

Tus otras apps: PixAgent, Lectura Veloz y LetraSync Pro.

### Apariencia

El **Tema** y el **Estilo de color** (**Clásico** o **Aurora**). El color de toda la app también se elige en **Funciones → Color del tema**.

### Avanzado

**Nivel de rendimiento**, el **Filtro del lápiz (modo Natural)** y **El archivo de ajustes**.

## El archivo de ajustes

Todos los ajustes viven en un archivo de texto, `pindesk.toml`, con sus comentarios. **Abrir el archivo** lo abre en tu editor. Lo que no está en la ventana de Ajustes sigue ahí, y lo cambiado a mano vale al reiniciar PinDesk.

## Sin internet

Ajustes funciona sin conexión. Solo bajar modelos (Indra, Qwen3-ASR, Vosk) y probar una clave del Asistente necesitan internet.

## Privacidad

Las claves que pegas (del Asistente o de conexiones) se guardan cifradas en este PC.

## Cómo funciona por dentro

La ventana de Ajustes lee el archivo `pindesk.toml` y enseña cada ajuste con su explicación. Al cerrar con **Listo** escribe solo lo que cambiaste, respetando los comentarios del archivo. Algunos ajustes valen al momento y otros desde el próximo arranque, y cada uno lo dice en su explicación.
