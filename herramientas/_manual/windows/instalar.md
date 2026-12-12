# Instalar PinDesk

Un solo instalador, sin permisos de administrador, que después se actualiza solo.

## Para qué sirve

El instalador `PinDesk-Windows-x64-Setup.exe` deja PinDesk listo en tu usuario de Windows, con sus accesos en el menú Inicio, y se encarga también de las actualizaciones y de la desinstalación.

## Cómo se usa

1. **Descarga** `PinDesk-Windows-x64-Setup.exe` desde la página de descarga de PinDesk.
2. **Ábrelo.** Si Windows muestra «Windows protegió su PC», pulsa **Más información** y luego **Ejecutar de todas formas** (abajo se explica por qué sale).
   (captura: el aviso de SmartScreen con «Más información» y «Ejecutar de todas formas»)
3. En la ventana **Instalar PinDesk**, marca **Crear un acceso directo en el escritorio** si lo quieres.
4. Pulsa **Instalar** y espera a que se llene la barra.
5. Pulsa **Abrir PinDesk**. Si algo falla, la ventana dice el motivo y ofrece **Reintentar**.
   (vídeo: la instalación completa, de abrir el .exe a «Abrir PinDesk»)
   (captura: la ventana del instalador con la barra de avance)

## Qué instala y dónde

- Se instala **solo para tu usuario**, en `%LOCALAPPDATA%\Programs\PinDesk`. Por eso no pide permisos de administrador.
- Crea **PinDesk** y **PinDesk Plantillas** en el menú Inicio y, si lo marcaste, el acceso del escritorio.
- Aparece en **Configuración → Aplicaciones**, desde donde se desinstala.
- Tus datos (chats, capturas, ajustes) van en `%APPDATA%\PinDesk` y `%LOCALAPPDATA%\PinDesk`.

### El aviso de SmartScreen

El instalador no va firmado con un certificado de firma de código. Por eso, la primera vez, Windows puede mostrar «Windows protegió su PC». No es un error: pulsa **Más información → Ejecutar de todas formas**.

### Permiso de red

Para que tus otros aparatos encuentren el PC al [sincronizar](sincronizar.md), Windows tiene que dejar pasar a PinDesk por el cortafuegos. Si no lo permitiste, la ventana de Sincronizar ofrece **Dar permiso de red**.

### Actualizaciones

PinDesk se actualiza sola. Cuando hay una versión nueva, la baja, comprueba que el archivo es el bueno (si no coincide, no instala nada) y la instala al cerrar PinDesk. También puedes mirarlo en **Ajustes → Cuenta → Actualizaciones** y pulsar **Actualizar**. Ver [Cuenta](cuenta.md).

### Instalar sin ventana

Para instalar en varios equipos o desde un script, el instalador acepta opciones en la línea de órdenes:

| Opción | Qué hace |
|---|---|
| `/S` | Instala sin ventana y al acabar abre PinDesk |
| `/S /ESCRITORIO` | Además crea el acceso directo del escritorio |
| `/S /NOABRIR` | No abre PinDesk al terminar |
| `--desinstalar` | Abre la ventana de desinstalar (con `/S`, sin ventana) |

Lo que pasa durante una instalación sin ventana queda apuntado en `%TEMP%\PinDesk-instalador.log`.

### Desinstalar

Ve a **Configuración → Aplicaciones**, busca PinDesk y elige **Desinstalar**. Se quitan el programa, los accesos y lo que PinDesk escribió en el registro. **Tus datos se quedan** salvo que marques «Borrar también mis datos».

### Versión portátil

Si junto a `pindesk.exe` hay un archivo `pindesk.toml`, PinDesk guarda todos sus datos en esa misma carpeta. Así puedes llevarla en un USB. En modo portátil no se puede elegir que arranque con Windows.

### ¿Y la Microsoft Store?

PinDesk ya está en la Microsoft Store, gratis: [PinDesk en la Microsoft Store](https://apps.microsoft.com/detail/9NKVP3K59V66). Desde allí se instala con un clic y la Store se encarga de las actualizaciones.

## Sin internet

Para instalar solo necesitas el archivo descargado. Las actualizaciones automáticas sí necesitan conexión; sin ella, PinDesk sigue funcionando con la versión que tienes.

## Cómo funciona por dentro

El instalador lleva dentro, comprimida, toda la carpeta de PinDesk. Si PinDesk está abierta, primero le pide que se cierre para que guarde lo suyo. Después saca cada archivo al lado del viejo y solo lo pone en su sitio si ha salido entero, así una instalación cortada no deja nada roto. Al final se copia a la carpeta del programa para poder desinstalar más adelante.
