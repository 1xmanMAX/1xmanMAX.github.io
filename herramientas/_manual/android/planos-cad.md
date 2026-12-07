# Planos CAD (DWG y DXF)

Abre planos de AutoCAD en el teléfono, acótalos, anótalos e imprime partes.

## Para qué sirve

Para consultar un plano en obra o en clase sin ordenador: ampliar un detalle, medir una distancia, apuntar una observación encima o sacar una lámina para imprimir. El plano se dibuja como líneas, así que se ve nítido a cualquier zoom.

## Cómo se usa

1. Toca el archivo .dwg o .dxf en un chat, o ábrelo con **Abrir un archivo** o **Abrir con › PinDesk**. Verás «Abriendo el plano…». (captura: el plano de la casita del chat Ejemplos abierto)
2. Mueve con un dedo y amplía pellizcando. **Toca dos veces** para ver todo el plano.
3. Abajo a la izquierda están las pestañas **Modelo** y sus presentaciones, como en AutoCAD.
4. Toca **Acotar plano** (la regla) y arrastra: el punto va en la mira, encima del dedo. Suelta para poner cada punto y toca ✓ (**Terminar la cota**). (vídeo: acotar una pared del plano de la casita, 8–10 s)
5. Para escribir encima, toca **Anotar** en el riel de la derecha. Para marcar zonas que imprimir, toca **Marco**.

## La barra del plano

| Botón | Qué hace |
|---|---|
| Luna / sol (**Fondo claro u oscuro**) | Cambia el fondo del plano. |
| **Letras del plano** (Aa) | Muestra si faltan tipos de letra del plano y te deja **Añadir letras…** (los archivos .shx o .ttf de tu ordenador). Sin ellas, los textos salen con letras parecidas. |
| **3D** | Abre el plano en el [visor 3D](modelos-3d-bim.md) para verlo en tres dimensiones. |
| **Preguntar al asistente sobre esta zona** | Arrastra sobre una parte del plano y escribe tu pregunta («¿Qué hay en esta zona del plano?»). Ver [Asistente de IA](asistente-ia.md). |
| **Coordenadas** | En planos con coordenadas reales. Ver [Planos georreferenciados](planos-georreferenciados.md). |
| **Acotar plano** | Medir sobre el plano. **Quitar el último punto**, **Borrar las cotas**, **Dejar de acotar**. |
| **Exportar** | Compartir el plano con lo anotado. |

## Imprimir una lámina

Con **Marco** en el riel, arrastra sobre las partes que quieres («Hojas: N · arrastra para otra»). Luego **Imprimir**. Puedes hacer una **Lámina para imprimir** **Con marco y membrete** (Proyecto, Título de la lámina, Dibujó, Fecha) y una **Escala normalizada** (1:50, 1:100, 1:250… la que quepa en el papel). Mantener pulsado el marco del riel imprime todo el plano en una hoja.

## Objetos lejanos

Si el plano tiene objetos sueltos muy lejos del dibujo, PinDesk centra lo importante y te avisa: toca dos veces para verlo todo, y otra vez para volver al dibujo.

## Editor del plano

En **Ajustes › Dibujar › Editor del plano** eliges el editor avanzado (estilo en el lateral, deshacer y rehacer) o el sencillo, y en **Barra del plano** qué herramientas salen al anotar.

## Rendimiento

En teléfonos más modestos o planos muy pesados, PinDesk aligera el dibujo por niveles y te lo dice («Optimización nivel N»). En **Ajustes › Rendimiento** puedes medir tu teléfono y ver el diagnóstico.

## Sin internet

Abrir, acotar, anotar e imprimir funcionan sin conexión. Preguntar al asistente necesita internet.

## Privacidad

El plano se lee en el teléfono. Solo si usas **Preguntar al asistente**, la imagen de la zona elegida se manda al asistente.

## Cómo funciona por dentro

PinDesk lleva un lector propio de DWG y DXF que extrae capas, bloques, textos y cotas, y los pinta como vectores en cada fotograma. Lo anotado, las cotas y los marcos se guardan en una capa aparte que viaja a tus otros aparatos (también al PC). Las letras SHX y TrueType que añades se guardan en el teléfono para todos los planos.
