# Replanteo y levantamiento

Lleva tus puntos de replanteo al campo, márcalos como hechos y apunta lo que tomas con la estación total.

```escena replanteo-puntos
alt: Se abre un archivo de puntos de una parcela y salen en el plano con su nombre; se cambian las etiquetas para ver código y cota, se abre la leyenda de códigos, se toca el punto 17 y salen su norte, su este y su cota; con Medir, de 7 a 9 salen la distancia horizontal e inclinada, el desnivel, la pendiente y el azimut.
pie: Los puntos del topógrafo, en el plano y con sus códigos. Toca uno para ver sus coordenadas o mide entre dos con **Medir**.
```

::: situacion
Compruebas en el móvil los puntos que tomó el topógrafo.
:::

## Para qué sirve

Para el trabajo de topografía en obra: ver en el teléfono la lista de puntos que hay que replantear, saber cuáles faltan, calcular desde la estación el azimut y la distancia a cada uno, y apuntar los puntos que vas tomando para exportarlos luego a Civil 3D.

## Cómo se usa

### Replantear puntos

1. Manda a un chat el archivo de puntos (.txt o .csv con nombre, norte, este, cota y código, por ejemplo en formato PNEZD de Civil 3D).
2. Un .txt de puntos se abre directamente en la pantalla de replanteo. Un .csv se abre como tabla: mantén pulsado el mensaje (o usa el menú **⋮** de la tabla) y toca **Ver puntos en plano**. ![Los puntos de una parcela en el plano, con su nombre](foto:replanteo-puntos/001)
3. PinDesk te enseña el **Formato detectado** (columnas, separador, cabecera). Si el dibujo sale girado o en espejo, toca el **Orden de las coordenadas** para cambiarlo.
4. Cambia entre **Plano** y **Lista**. En la lista filtra por **Todos**, **Faltan** o **Hechos**, o usa **Buscar punto por nombre**.
5. Toca un punto y luego **Marcar hecho**. El contador dice «N de M hechos». **Siguiente que falta** te lleva al próximo. (vídeo: marcar un punto como hecho y pasar al siguiente, 6–8 s)
6. Al terminar, **Exportar el avance (CSV)**.

### Desde la estación

Elige la **Estación** y el **Punto atrás**. Para cada punto verás el **Azimut**, el **Ángulo horizontal**, la **Distancia horizontal** y el **Desnivel**. También puedes calcular **Desde mi posición**. **Copiar N, E, Z** copia las coordenadas del punto.

### Apuntar un levantamiento

1. En un chat, toca el clip › **MÁS** › **Levantamiento**, o abre **Estación total** desde la pantalla de replanteo.
2. Toca **+ Punto** y escribe el punto tomado: **A mano** (coordenadas) o por **Radiación** desde la estación (ángulo horizontal, distancia horizontal o inclinada, ángulo vertical cenital o de elevación, altura de instrumento y de prisma, código). **Guardar y otro** para seguir.
3. Toca **Trazar una línea** y los puntos uno tras otro; **Cerrar la figura** para un polígono (verás su longitud y su área) o **Unir por código**.
4. Exporta con **Exportar puntos (PNEZD, Civil 3D)** o **Exportar DXF (puntos y líneas)**. También puedes **Importar archivo**.

## Ver y dibujar

- **Malla**: sin malla, automática según el zoom o fija.
- **Unir puntos**: sin unir, en el orden del archivo o en el orden en que los toques. **Borrar el trazo** lo quita.
- **Etiquetas**: ninguna, nombre, nombre y código, o nombre, código y cota. **Leyenda de códigos** con sus colores.
- **Medir** (la regla de arriba): toca dos puntos y verás la distancia horizontal e inclinada, el desnivel, la pendiente y el azimut.
- **Ver todos los puntos**, **Ver como tabla**, **Ver como texto** y **Ver en 3D** (con la superficie del terreno).
- **Vista de satélite** de fondo, con el sistema de coordenadas elegido (menú **⋮**). Ver [Planos georreferenciados](planos-georreferenciados.md).

## Sin internet

Todo funciona sin conexión, salvo el fondo de satélite.

## Privacidad

Los puntos se quedan en el teléfono. **Desde mi posición** usa la ubicación solo en ese momento y con la app abierta.

## Cómo funciona por dentro

PinDesk mira dentro del archivo para adivinar qué columna es cada cosa y en qué orden van las coordenadas; si no lo puede saber, te lo dice para que lo confirmes. Las cuentas de la estación (azimut, ángulos, distancias reducidas) se hacen en el teléfono. Lo marcado como hecho se guarda junto al archivo y viaja a tus otros aparatos.
