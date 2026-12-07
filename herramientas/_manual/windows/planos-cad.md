# Planos de AutoCAD

Abre, mide, anota e imprime planos DWG y DXF sin tener AutoCAD.

## Para qué sirve

Para revisar un plano en obra o en clase: verlo entero, acotar una distancia, apuntar algo encima, poner marcadores e imprimir solo la parte que te interesa. Se abre en un momento, también en equipos modestos.

## Cómo se usa

1. Abre el `.dwg` o `.dxf` desde un chat, desde el Explorador o con **Funciones → Abrir un archivo**.
2. Muévete arrastrando y acerca con la rueda. **Ver todo el plano** (`F`) lo encaja entero.
3. Para medir, pulsa **Acotar plano** (`D`): haz clic en los puntos; doble clic o `Enter` termina y `Esc` sale. **Borrar las cotas** (`Supr`) las quita.
4. Para escribir o dibujar encima, pulsa **Anotar** (`A`).
5. Para imprimir una parte, pulsa **Marcos para imprimir** (`I`), arrastra un recuadro y pulsa **Imprimir…** (`Ctrl` + `P`).
   (vídeo: abrir un plano, acotar una pared con D y marcar un recuadro para imprimir)
   (captura: un plano abierto con una cota y la barra de botones a la vista)

## La barra del plano

Pasa el ratón por cada botón y sale su nombre con su tecla:

| Botón | Tecla |
|---|---|
| Ver todo el plano | `F` |
| Fondo claro u oscuro | `B` |
| Acotar plano | `D` |
| Marcos para imprimir | `I` |
| Anotar | `A` |
| Marcador aquí | `Ctrl` + `M` |
| Ver en 3D | `3` |
| Letras del plano… | `L` |
| Siempre encima | `T` |
| Pantalla completa | `F11` |
| Imprimir… | `Ctrl` + `P` |
| Exportar (HTML, PDF, PNG, DXF…)… | `Ctrl` + `E` |
| Cerrar | `Esc` |

También están **Guardar en un chat** (si lo abriste de paso), **Presentaciones del plano** (el **Modelo** y cada presentación) y **Preguntar al asistente sobre esta zona**.

## Letras que faltan

Si el plano pide letras (SHX, TTF…) que no están en tu PC, sus textos salen con otras parecidas y PinDesk te avisa («Faltan N letras del plano»). En **Letras del plano…** puedes **Añadir letras (SHX, TTF, OTF, TTC)…**; suelen estar en la carpeta `Fonts` de AutoCAD o junto al plano que te pasaron.

## Planos con 3D y Civil 3D

- Si el plano tiene sólidos, superficies o mallas en 3D, pulsa `3` para verlos. Si solo tiene 3D, se abre directamente en el [visor 3D](modelos-3d.md).
- Los objetos de Civil 3D se ven si se guardaron con su dibujo; si no, PinDesk te dice cuántos faltan y cómo guardarlos.

## Exportar

**Exportar** saca el plano como página web (HTML), PDF, PNG o DXF, entre otros. La página web se abre en cualquier navegador, con capas, grosores y anotaciones que se pueden encender y apagar.

## Sin internet

Abrir, medir, anotar e imprimir funcionan sin conexión.

## Privacidad

El plano se abre en tu PC. Solo **Preguntar al asistente sobre esta zona** manda algo fuera, y solo si lo usas.

## Cómo funciona por dentro

PinDesk lee el DWG o el DXF y convierte cada línea, arco y texto en figuras que dibuja la tarjeta gráfica, por eso moverse por un plano grande va fluido. Al acotar, el clic se engancha a los puntos del dibujo y la medida sale en las unidades del plano. Las cotas, los marcos y lo anotado se guardan aparte, sin cambiar tu archivo.
