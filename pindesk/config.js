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
        {
          "texto": "Descargar",
          "url": "https://github.com/1xmanMAX/PINDESK-/releases/latest/download/PinDesk-Windows-x64-Setup.exe",
          "principal": true
        },
        {
          "texto": "Microsoft Store",
          "url": null
        }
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
        {
          "texto": "Descargar APK",
          "url": "https://github.com/1xmanMAX/PINDESK-/releases/latest/download/PinDesk-Android.apk",
          "principal": true
        },
        {
          "texto": "Google Play (prueba cerrada)",
          "url": "https://play.google.com/apps/testing/com.mairumax.pindesk"
        }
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
        {
          "texto": "App Store",
          "url": null
        }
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
        {
          "texto": "App Store",
          "url": null
        },
        {
          "texto": "Descargar",
          "url": null
        }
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
        {
          "texto": "Descargar",
          "url": null
        }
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
      "que_hace": "Escáner de documentos para Android que entrega PDF de varias páginas.",
      "integracion": "«Escanear» en la hoja de adjuntar del chat abre su cámara y el PDF escaneado entra solo en el chat, listo para leer y anotar."
    },
    {
      "id": "universal-editor",
      "nombre": "Universal Editor",
      "icono": "editor",
      "repo": null,
      "privado": true,
      "en_integracion": false,
      "orbita": 1,
      "que_hace": "Editor de documentos: edita lo que PinDesk enseña y lleva el historial de cambios.",
      "integracion": "«Editar en Universal Editor» abre el archivo del chat allí; cada cambio que guardas vuelve a PinDesk con la marca «Editado»."
    },
    {
      "id": "calculator-promax",
      "nombre": "Calculator PROMAX",
      "icono": "calculadora",
      "repo": null,
      "privado": true,
      "en_integracion": false,
      "orbita": 2,
      "que_hace": "Calculadora científica y algebraica al estilo de la Casio ClassPad.",
      "integracion": "Su motor de álgebra va dentro de PinDesk: una nota del chat que empieza por «=» sale con su resultado debajo."
    },
    {
      "id": "letrasync-pro",
      "nombre": "LetraSync Pro",
      "icono": "letras",
      "repo": "https://github.com/1xmanMAX/LetraSync-Pro",
      "privado": false,
      "en_integracion": false,
      "orbita": 1,
      "que_hace": "Sincroniza la letra de una canción con su audio, línea a línea.",
      "integracion": "PinDesk le manda la canción y su letra; vuelve la letra con sus tiempos y, si la retocas allí, llega sola a la misma canción."
    },
    {
      "id": "lectura-veloz",
      "nombre": "Lectura Veloz",
      "icono": "lectura",
      "repo": "https://github.com/1xmanMAX/Speed-Reading-Tool",
      "privado": false,
      "en_integracion": false,
      "orbita": 1,
      "que_hace": "Lectura rápida palabra a palabra para leer documentos más deprisa.",
      "integracion": "«Lectura veloz» abre el documento ya cargado en el punto de la voz de PinDesk, y su avance vuelve a PinDesk mientras lees."
    },
    {
      "id": "flow-launcher-android",
      "nombre": "Flow Launcher Android",
      "icono": "buscador",
      "repo": "https://github.com/1xmanMAX/Flow-Launcher-Android",
      "privado": false,
      "en_integracion": false,
      "orbita": 2,
      "que_hace": "Lanzador y buscador para Android.",
      "integracion": "Escribir «p» y algo en Flow enseña archivos, tareas y chats de PinDesk, y deja apuntar tareas o mandar mensajes sin abrir PinDesk."
    },
    {
      "id": "plugin-flow-launcher",
      "nombre": "Plugin de PinDesk para Flow Launcher",
      "icono": "plugin",
      "repo": "https://github.com/1xmanMAX/PIXPIN_PRO_PLUGIN_FLOWLAUNCHER",
      "privado": false,
      "en_integracion": false,
      "orbita": 2,
      "que_hace": "Complemento de PinDesk para el lanzador Flow Launcher de Windows.",
      "integracion": "Con la palabra clave «p» busca en tus proyectos, tareas y archivos de PinDesk desde Flow Launcher y actúa sobre ellos."
    },
    {
      "id": "anki",
      "nombre": "Anki (ANKI-MAXPRO)",
      "icono": "tarjetas",
      "repo": "https://github.com/1xmanMAX/ANKI-MAXPRO",
      "privado": false,
      "en_integracion": false,
      "orbita": 1,
      "que_hace": "Tarjetas de repaso espaciado. Funciona con Anki y con la versión ANKI-MAXPRO.",
      "integracion": "«Enviar a Anki» convierte una nota, una foto o una clase grabada en tarjetas y las mete en su mazo, o prepara el archivo para importar."
    },
    {
      "id": "pixagent",
      "nombre": "PixAgent",
      "icono": "agente",
      "repo": "https://github.com/1xmanMAX/agente-ia-avanzado-",
      "privado": false,
      "en_integracion": false,
      "orbita": 2,
      "que_hace": "Agente de IA para trabajos de varios pasos: informes, diagramas, planos con fotos.",
      "integracion": "PinDesk le pasa lo que necesita varios pasos y el resultado vuelve al chat y, si quieres, fijado en pantalla."
    },
    {
      "id": "rusty-files",
      "nombre": "Rusty Files",
      "icono": "archivos",
      "repo": "https://github.com/1xmanMAX/rustyfiles",
      "privado": false,
      "en_integracion": true,
      "orbita": 2,
      "que_hace": "Explorador de archivos para Windows y macOS que nunca se congela, escrito en Rust.",
      "integracion": "Su página de Inicio enseña las acciones rápidas, las tareas abiertas y los últimos chats de PinDesk, leídos de sus propios archivos."
    },
    {
      "id": "canvas-de-citas",
      "nombre": "Canvas de citas",
      "icono": "citas",
      "repo": "https://github.com/1xmanMAX/canvas-de-citas",
      "privado": false,
      "en_integracion": true,
      "orbita": 2,
      "que_hace": "Organiza y verifica citas académicas; en integración con PinDesk",
      "integracion": "Tu tesis en un tablero de fuentes y citas. Ya trae un receptor para pasar archivos desde PixPin; la integración con PinDesk está en curso."
    }
  ]
}/*DATOS:FIN*/;
