/* Web de PinDesk: ÚNICO sitio de datos (enlaces, estados, requisitos y apps conectadas).
   Lo leen la portada (portada.js) y el generador del manual (herramientas/generar-docs.py).
   Entre las marcas DATOS:INICIO y DATOS:FIN tiene que haber JSON válido (comillas dobles, sin comas finales).
   - url: null → el botón sale como «Próximamente», deshabilitado.
   - apps: si existe herramientas/_manual/apps-conectadas.json, generar-docs.py reescribe esta lista desde allí.
     repo: null → «Repositorio próximamente»; privado: true → «Repositorio privado» (sin enlace);
     en_integracion: true → borde y haz punteados. orbita: 1 (interior) o 2 (exterior). */
window.PINDESK = /*DATOS:INICIO*/{
  "sitio": "https://mairumax.me",
  "base": "/pindesk/",
  "descripcion": "Captura la pantalla, deja notas e imágenes flotando encima de tus ventanas, anótalas y guárdalo todo en proyectos con forma de chat.",
  "plataformas": [
    {
      "id": "windows",
      "nombre": "Windows",
      "subtitulo": "PC con Windows",
      "estado": "disponible",
      "estado_texto": "Disponible",
      "requisito": "Windows 10 (21H2 o posterior) y Windows 11, de 64 bits",
      "descargas": [
        { "texto": "Descargar", "url": "https://github.com/1xmanMAX/PINDESK-/releases/latest/download/PinDesk-Windows-x64-Setup.exe", "principal": true },
        { "texto": "Microsoft Store", "url": null }
      ]
    },
    {
      "id": "android",
      "nombre": "Android",
      "subtitulo": "Teléfonos y tabletas",
      "estado": "beta",
      "estado_texto": "Beta",
      "requisito": "Android 10 o posterior",
      "descargas": [
        { "texto": "Descargar APK", "url": "https://github.com/1xmanMAX/PINDESK-/releases/latest/download/PinDesk-Android.apk", "principal": true },
        { "texto": "Google Play (prueba cerrada)", "url": "https://play.google.com/apps/testing/com.mairumax.pindesk" }
      ]
    },
    {
      "id": "ios",
      "nombre": "iOS",
      "subtitulo": "iPhone y iPad",
      "estado": "desarrollo",
      "estado_texto": "En desarrollo",
      "requisito": "iPadOS 18 o posterior; el iPhone usa la misma app",
      "descargas": [
        { "texto": "App Store", "url": null }
      ]
    },
    {
      "id": "mac",
      "nombre": "Mac",
      "subtitulo": "macOS",
      "estado": "desarrollo",
      "estado_texto": "En desarrollo",
      "requisito": "macOS 15 o posterior, Apple Silicon o Intel",
      "descargas": [
        { "texto": "App Store", "url": null },
        { "texto": "Descargar", "url": null }
      ]
    },
    {
      "id": "linux",
      "nombre": "Linux",
      "subtitulo": "Escritorio Linux",
      "estado": "proximamente",
      "estado_texto": "Próximamente",
      "requisito": "Requisitos por anunciar",
      "descargas": [
        { "texto": "Descargar", "url": null }
      ]
    }
  ],
  "apps": [
    {
      "id": "escaner-pro-max",
      "nombre": "Escáner Pro Max",
      "icono": "escaner",
      "repo": null,
      "privado": false,
      "en_integracion": false,
      "orbita": 1,
      "que_hace": "Escanea documentos con la cámara del teléfono.",
      "integracion": "Un botón en PinDesk abre el escáner y el documento vuelve al chat con su marca «Escaneado»."
    },
    {
      "id": "universal-editor",
      "nombre": "Universal Editor",
      "icono": "editor",
      "repo": null,
      "privado": true,
      "en_integracion": false,
      "orbita": 1,
      "que_hace": "Suite de oficina local: documentos, hojas de cálculo y presentaciones.",
      "integracion": "«Editar en Universal Editor» abre el Word, Excel o Markdown del chat; lo que guardas vuelve a PinDesk con la marca «Editado»."
    },
    {
      "id": "calculator-promax",
      "nombre": "Calculator PROMAX",
      "icono": "calculadora",
      "repo": null,
      "privado": true,
      "en_integracion": false,
      "orbita": 2,
      "que_hace": "Calculadora científica y algebraica con resultados exactos y decimales.",
      "integracion": "Forma parte del ecosistema de PinDesk; su conexión se detalla en el manual."
    },
    {
      "id": "letrasync-pro",
      "nombre": "LetraSync Pro",
      "icono": "letras",
      "repo": "https://github.com/1xmanMAX/letrasync-pro",
      "privado": false,
      "en_integracion": false,
      "orbita": 1,
      "que_hace": "Sincroniza la letra de una canción con su audio, sin conexión.",
      "integracion": "En Android, PinDesk le pasa la canción y la letra sincronizada vuelve sola a PinDesk."
    },
    {
      "id": "lectura-veloz",
      "nombre": "Lectura Veloz",
      "icono": "lectura",
      "repo": "https://github.com/1xmanMAX/Speed-Reading-Tool",
      "privado": false,
      "en_integracion": false,
      "orbita": 1,
      "que_hace": "Lectura rápida con varios modos, ejercicios y estadísticas.",
      "integracion": "«Lectura veloz» abre el documento ya cargado, y el punto de lectura va y vuelve entre las dos apps."
    },
    {
      "id": "flow-launcher-android",
      "nombre": "Flow Launcher Android",
      "icono": "buscador",
      "repo": "https://github.com/1xmanMAX/Flow-Launcher-Android",
      "privado": false,
      "en_integracion": false,
      "orbita": 2,
      "que_hace": "Buscador universal y ligero para Android, con burbuja flotante y plugins.",
      "integracion": "Escribe «p …» y busca en PinDesk, o apunta una tarea o una nota sin abrir la app."
    },
    {
      "id": "plugin-flow-launcher",
      "nombre": "Plugin Flow Launcher",
      "icono": "plugin",
      "repo": null,
      "privado": false,
      "en_integracion": false,
      "orbita": 2,
      "que_hace": "Complemento de PinDesk para Flow Launcher en Windows.",
      "integracion": "«p t comprar sellador» apunta la tarea en PinDesk; «p n» crea una nota y «p g» busca en la galería."
    },
    {
      "id": "anki",
      "nombre": "Anki",
      "icono": "tarjetas",
      "repo": "https://github.com/1xmanMAX/ANKI-MAXPRO",
      "privado": false,
      "en_integracion": false,
      "orbita": 1,
      "que_hace": "Tarjetas de estudio con repaso espaciado.",
      "integracion": "PinDesk envía mensajes y lecciones como tarjetas para repasarlas en Anki."
    },
    {
      "id": "pixagent",
      "nombre": "PixAgent",
      "icono": "agente",
      "repo": null,
      "privado": true,
      "en_integracion": false,
      "orbita": 2,
      "que_hace": "Agente de inteligencia artificial.",
      "integracion": "Forma parte del ecosistema de PinDesk; su conexión se detalla en el manual."
    },
    {
      "id": "rusty-files",
      "nombre": "Rusty Files",
      "icono": "archivos",
      "repo": "https://github.com/1xmanMAX/RustyFiles",
      "privado": false,
      "en_integracion": true,
      "orbita": 2,
      "que_hace": "Gestor de archivos.",
      "integracion": "En integración con PinDesk."
    },
    {
      "id": "canvas-de-citas",
      "nombre": "Canvas de citas",
      "icono": "citas",
      "repo": "https://github.com/1xmanMAX/canvas-de-citas",
      "privado": false,
      "en_integracion": true,
      "orbita": 2,
      "que_hace": "Organiza citas y referencias académicas en un lienzo.",
      "integracion": "En integración con PinDesk."
    }
  ]
}/*DATOS:FIN*/;
