# Modelos 3D

Recorre modelos de Revit e IFC, terrenos y modelos de estructuras, y córtalos por donde quieras.

## Para qué sirve

Para revisar un edificio o una estructura en 3D sin tener Revit: girarlo, ver una planta, cortar con una caja de sección, aislar un elemento, medir y hasta pasear por dentro en primera persona.

## Cómo se usa

1. Abre el `.ifc`, `.rvt` o `.rfa` (o un modelo de estructuras) desde un chat, desde el Explorador o con **Funciones → Abrir un archivo**.
2. **Arrastra** para girar, **botón derecho** para mover y **rueda** para acercar. **Ver todo el modelo** (`F`) lo encaja.
3. Haz **clic** en un elemento para ver qué es, y otro clic para **aislarlo**.
4. Pulsa **Caja de sección** (`C`) para cortar el modelo y ver su interior. Otra `C` esconde la caja sin quitar el corte; **Quitar corte** (`Mayús` + `C`) lo deja entero.
5. Pulsa **Aristas** (`E`) para ver u ocultar los bordes, y **Vista en planta** (`P`) para mirarlo desde arriba.
   (vídeo: abrir un modelo IFC, cortarlo con la caja de sección y pasar a vista en planta)
   (captura: un modelo con la caja de sección puesta y el panel de niveles abierto)

## Las teclas del visor 3D

| Botón | Tecla |
|---|---|
| Ver todo el modelo | `F` |
| Fondo claro u oscuro | `B` |
| Caja de sección | `C` |
| Quitar corte | `Mayús` + `C` |
| Aislar lo elegido | `I` |
| Niveles y categorías | `L` |
| Aristas | `E` |
| Vista en planta | `P` |
| Modo paseo | `V` |
| Siempre encima | `T` |
| Cerrar | `Esc` |

## Niveles y categorías

**Niveles y categorías** (`L`) abre un panel con los **NIVELES** y las **CATEGORÍAS** del modelo (o sus **CAPAS**). Enciende y apaga lo que quieras ver, o pulsa **Mostrar todo**.

## Medir

Pulsa **Medir** y haz clic en dos puntos del modelo: sale la distancia y la diferencia de altura. `Esc` deja de medir.

## Modo paseo

**Paseo en primera persona** (`V`) te mete dentro del modelo:

- **Andar: creativo, como en Minecraft (no atraviesas nada)**: WASD o flechas para andar, arrastrar para mirar, `Espacio` para saltar.
- **Volar: fantasma (atraviesas todo)**: para moverte libre por el edificio.

Una brújula te dice hacia dónde miras. En **Ajustes del paseo** cambias la sensibilidad, el campo de visión y el balanceo al andar.
(vídeo: un paseo en primera persona por una planta del edificio)

## Marcadores, marcos y anotar

- **Marcador aquí** guarda la vista con el corte y lo oculto.
- **Imprimir los marcos…**: arrastra recuadros y imprime solo eso.
- **Anotar sobre esta vista**: lo anotado solo se ve en la vista de ese marcador.

## Sin internet

El visor 3D funciona sin conexión.

## Privacidad

El modelo se abre en tu PC y no sale de él.

## Cómo funciona por dentro

PinDesk lee el modelo y convierte cada elemento en mallas que pinta la tarjeta gráfica, guardando de cada uno su nivel, su categoría y sus datos. La caja de sección recorta lo que queda fuera en el momento de pintar, sin cambiar el modelo. En el modo paseo, PinDesk prepara primero el suelo y las paredes para que no los atravieses.
