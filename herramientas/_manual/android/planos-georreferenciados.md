# Planos georreferenciados

Lee coordenadas reales sobre un plano, ponle una ortofoto o el satélite de fondo y sitúate en él.

## Para qué sirve

En topografía y obra civil, un plano dibujado en coordenadas UTM sirve para saber dónde está cada punto en el terreno. PinDesk te deja tocar el plano para leer sus coordenadas, buscar puntos COGO, ver la ortofoto debajo y, si estás en el sitio, ver tu posición sobre el plano.

## Cómo se usa

1. Abre un plano DWG o DXF dibujado en coordenadas reales (ver [Planos CAD](planos-cad.md)).
2. Toca **Coordenadas** en la barra del plano. Aparece una mira: «Toca el plano para leer sus coordenadas». (captura: la mira de coordenadas con el este y el norte de un punto)
3. Elige el **Sistema de coordenadas** si el plano no lo dice. Escribe en el buscador, por ejemplo «WGS84 19S» o «SIRGAS 18». Si el plano lo trae, verás «Del dibujo: …».
4. Toca un punto: verás su este, su norte y su zona. Usa **Copiar coordenadas** o **Abrir en mapas**.
5. Toca **Mi posición** para ver dónde estás sobre el plano. Android te pedirá permiso de ubicación la primera vez. (vídeo: activar Mi posición sobre un plano georreferenciado, 6–8 s)

## Puntos COGO

Si el plano tiene puntos de Civil 3D, **Puntos COGO** los lista («N puntos») y te deja **Buscar número o coordenada**. Si algunos objetos de Civil 3D se guardaron sin su dibujo, PinDesk te dice cómo volver a guardarlos para verlos.

## Ortofoto

Con **Ortofoto** pones la foto aérea debajo del plano, con **Fondo transparente** si lo prefieres. Formatos:

- **GeoTIFF**, o un **JPG con su .jgw** del mismo nombre.
- **ECW** versiones 1 y 2. La versión 3, JPEG 2000 y MrSID no se leen: PinDesk te indica cómo exportarla en un formato que sí.

Pon la ortofoto junto al plano en el mismo chat, o dentro del mismo ZIP.

## Vista de satélite

El botón **Vista de satélite** pone de fondo la imagen de satélite de la zona, con un **Velo** para atenuarla. Necesita que elijas antes el sistema de coordenadas (**Datum** y **Zona UTM**, **Norte** o **Sur**). Si las coordenadas del plano son locales, no se pueden situar en el mapa y PinDesk te lo dice.

## Sin internet

Leer coordenadas, los puntos COGO, la ortofoto y tu posición funcionan sin conexión. La **Vista de satélite** necesita internet para descargar las imágenes: sin red, verás «Sin conexión: el fondo de satélite no se puede descargar».

## Privacidad

Tu posición se calcula en el teléfono y solo mientras tienes **Mi posición** activa con la app abierta; no se guarda ni se manda a ningún sitio. Para el fondo de satélite, PinDesk pide las imágenes de la zona al servicio de mapas.

## Cómo funciona por dentro

PinDesk convierte las coordenadas del dibujo al sistema que elijas (UTM y otros) con sus propias fórmulas, sin conexión. La ortofoto se lee por trozos según el zoom, para no llenar la memoria. Las imágenes de satélite se guardan en caché, así que una zona ya vista se vuelve a mostrar más rápido.
