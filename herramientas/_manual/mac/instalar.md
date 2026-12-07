# Instalar PinDesk en el Mac

Qué necesitas, cómo se abre la primera vez y qué permisos pide.

## Para qué sirve

Esta página explica cómo poner PinDesk en marcha en un Mac. Hoy **no hay descarga pública**: la app está en desarrollo y solo existen compilaciones de prueba. Cuando haya descarga, se anunciará en [Estado y novedades](estado-y-novedades.md) y en [Estado de las plataformas](../estado-plataformas.md).

## Requisitos

- macOS 15 (Sequoia) o posterior.
- Un Mac con Apple Silicon o con Intel (la app es universal).

## Cómo se usa

Si tienes una compilación de prueba de `PinDesk.app`:

1. **Muévela a Aplicaciones.** Si tenías una app antigua llamada `PixPin.app`, bórrala: es la misma app con el nombre viejo y usa los mismos datos.
   (vídeo: arrastrar PinDesk.app a la carpeta Aplicaciones)
2. **Ábrela con doble clic.** Como aún no está firmada con una cuenta de desarrollador de Apple, macOS la bloquea la primera vez.
3. **Permite abrirla.** Ve a **Ajustes del Sistema › Privacidad y seguridad**, baja hasta **Seguridad** y pulsa **Abrir igualmente**.
   (captura: el botón «Abrir igualmente» en Privacidad y seguridad)
4. **Busca el icono en la barra de menús.** PinDesk vive arriba a la derecha; al abrirla sale también la ventana de Proyectos.
5. **Da el permiso de grabación de pantalla** cuando captures por primera vez: **Privacidad y seguridad › Grabación de pantalla y audio del sistema**, activa PinDesk y vuelve a abrir la app (macOS solo aplica este permiso al reiniciarla).
   (vídeo: el aviso de PinDesk y el botón «Abrir Ajustes»)

## Los permisos que pide

### Grabación de pantalla

Imprescindible para capturar, para el pin en vivo y para grabar la pantalla.

### Accesibilidad

Opcional. Lo necesitan la captura con scroll que baja sola, **Manejar la zona** de un pin en vivo y los gestos con Option en cualquier app. Sin él, todo lo demás funciona.

### Micrófono

Para las notas de voz, el dictado y **Grabar clase o reunión**. Si falta, PinDesk lo dice y te lleva a **Ajustes del Sistema › Privacidad › Micrófono**.

### Red local

Para sincronizar con tus otros aparatos por la Wi‑Fi.

## Sin internet

PinDesk funciona sin internet. Solo necesitan red la sincronización (tu Wi‑Fi local, sin servidores), el asistente en la nube y el fondo de satélite de los planos.

## Privacidad

Tus datos se guardan en tu Mac, en `~/Library/Application Support/PixPinMax`. Esta edición funciona sin cuenta.

## Cómo funciona por dentro

La app se monta a partir de su código: primero se compila el núcleo en Rust como una biblioteca para Swift y luego la app con sus extensiones (Siri y Atajos, Compartir y Vista Rápida). Una compilación automática en un Mac en la nube la prueba y comprueba que arranca. Como no está firmada por Apple, macOS la trata como una app de origen desconocido hasta que la permites a mano.
