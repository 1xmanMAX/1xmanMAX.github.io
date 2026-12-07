# Requisitos

Qué necesita tu PC para usar PinDesk en Windows.

## Para qué sirve

Antes de descargar, comprueba que tu equipo es compatible. PinDesk está hecho para funcionar bien también en equipos modestos o de hace años.

## Cómo se usa

1. Abre **Configuración → Sistema → Información** en Windows.
2. Mira **Tipo de sistema**: tiene que decir «sistema operativo de 64 bits, procesador x64».
3. Mira **Especificaciones de Windows → Versión**: Windows 10 21H2 o posterior, o cualquier Windows 11.
   (vídeo: abrir Configuración → Sistema → Información y leer el tipo de sistema y la versión)
   (captura: la pantalla «Información» de Windows con el tipo de sistema y la versión)

## Lo que hace falta

| | Requisito |
|---|---|
| Sistema | Windows 10 versión 21H2 o posterior, o Windows 11 |
| Procesador | x64 (64 bits). No hay versión para procesadores ARM ni de 32 bits |
| Permisos | Una cuenta normal de Windows: **no** hace falta ser administrador |
| Cuenta de PinDesk | No hace falta. Iniciar sesión es opcional (ver [Cuenta](cuenta.md)) |

### Equipos modestos

PinDesk mide tu equipo al arrancar y, si es de gama de entrada o de hace años, aligera solo lo que más pesa: animaciones, fundidos, el detalle de los planos al moverlos o la resolución de las imágenes. Puedes verlo y cambiarlo en **Ajustes → Avanzado** y en **Ajustes → General → Rendimiento**, donde también sale «Recomendado para este equipo». Ver [Ajustes](ajustes.md).

### Lo que conviene tener

- **Micrófono**, para las notas de voz y para [grabar clases y reuniones](grabar-clase.md).
- **Microsoft Edge**, que viene con Windows: el timeline lo usa para sacar su PDF.
- **Un idioma con reconocimiento de texto** instalado en Windows, para copiar el texto de las capturas con el motor de Windows.

## Sin internet

PinDesk funciona sin conexión. Solo necesitan internet algunas cosas concretas: bajar por primera vez los modelos de voz o de texto, actualizarse, el [Asistente](asistente.md) y las voces de Microsoft del lector.

## Cómo funciona por dentro

PinDesk es un programa nativo de Windows de 64 bits. Al arrancar mira cuánta memoria, cuántos núcleos y qué gráfica tiene tu equipo y lo clasifica como gama alta, media o de entrada. Según eso activa en automático las optimizaciones que tocan. Si prefieres decidirlo tú, cada una se puede forzar desde Ajustes.
