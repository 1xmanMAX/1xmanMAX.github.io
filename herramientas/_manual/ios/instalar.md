# Instalar PinDesk en iPhone y iPad

Por qué hoy no se puede instalar y qué hará falta cuando se pueda.

## Para qué sirve

Esta página explica la situación de la instalación en iOS. Hoy **no hay forma pública de instalar PinDesk** en un iPhone o un iPad: no está en la App Store ni en TestFlight, y su compilación automática está rota desde noviembre de 2026.

## Requisitos

- iPhone o iPad con iOS o iPadOS 18 o posterior.
- La misma app sirve para los dos (es universal).

## Cómo se usa

Mientras no haya descarga:

1. Usa PinDesk en **Android** o **Windows** (y en el Mac cuando tenga descarga), que se sincronizan entre sí.
2. Vuelve a [Estado y novedades](estado-y-novedades.md) o a [Estado de las plataformas](../estado-plataformas.md) para saber cuándo cambia.

Cuando la app esté disponible, al abrirla por primera vez:

1. **Permite la red local** cuando iOS lo pregunte: sin ese permiso no encuentra tus otros aparatos.
   (captura: el aviso de red local de iOS)
2. **Permite la cámara** para hacer fotos, escanear documentos y leer el QR del grupo.
3. **Permite el micrófono** para notas de voz, dictado y clases.
4. **Abre PinDesk una vez** antes de usar la extensión Compartir.

## Sin internet

La app funciona sin internet. La sincronización usa tu Wi‑Fi local, sin servidores.

## Privacidad

Tus datos se guardan dentro de la app, en tu aparato. Esta edición funciona sin cuenta.

## Cómo funciona por dentro

La app se monta en un Mac con Xcode: primero se compila el núcleo en Rust para el iPhone y el iPad y luego la app con sus extensiones (Compartir, Widgets y Safari). Una compilación automática lo intenta en cada cambio; desde noviembre falla en el paso de compilar para el simulador, por eso ahora mismo no sale ninguna app.
