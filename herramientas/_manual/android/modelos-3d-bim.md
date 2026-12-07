# Modelos 3D y BIM (IFC y Revit)

Recorre un modelo de edificio en 3D, córtalo, mide y consulta sus láminas y datos.

## Para qué sirve

Para revisar un proyecto BIM en el teléfono: girarlo, cortarlo para ver por dentro, ocultar categorías, medir, pasear por él como en un videojuego y ver sus plantas, cortes, láminas y tablas sin abrir Revit.

## Cómo se usa

1. Toca el archivo .ifc, .rvt o .rfa en un chat, o ábrelo con **Abrir un archivo**. Verás «Abriendo el modelo…» (un Revit se pasa antes a IFC: «Pasando el Revit a IFC…»). (captura: la casita en 3D del chat Ejemplos)
2. Gira con un dedo, mueve con dos y pellizca para ampliar.
3. Toca **Niveles y categorías** para ver la lista de **NIVELES** y **CATEGORÍAS**: toca para encender o apagar, **mantén pulsado para dejar solo ese**.
4. Toca **Caja de sección** para cortar el modelo con una caja que mueves con el dedo. **Quitar corte** lo devuelve. (vídeo: cortar la casita con la caja de sección y moverla, 8–10 s)
5. Toca **Medir** y toca dos puntos del modelo: verás la distancia y la diferencia de altura.

## Los botones del visor 3D

| Botón | Qué hace |
|---|---|
| **Aristas** | Muestra u oculta las líneas de los bordes. |
| **Vista en planta** | Mira el modelo desde arriba. |
| **Caja de sección** | Corta el modelo. **Esconder la caja (el corte se queda)**. |
| **Niveles y categorías** | Qué se ve, por planta y por tipo de elemento. |
| **Medir** | Distancia entre dos puntos, con su altura. |
| **Ocultar** / **Aislar** / **Mostrar todo** | Con un elemento elegido: esconderlo, dejar solo ese, o volver a verlo todo («N ocultos»). |
| **Al croquis 3D** | Lleva el modelo al [croquis 3D](croquis-3d.md) para dibujar sobre él. |
| **Modo paseo** | Camina por dentro del edificio. |
| **Datos y planos** | Las fichas del proyecto (ver abajo). |
| **Exportar** | Compartir. |

Con el riel de la derecha (**Marcador**, **Anotar**, **Marco**) guardas vistas, dibujas encima y marcas lo que imprimir.

## Modo paseo

Entra en **Modo paseo** y muévete con el joystick; arrastra para mirar.

- **Fantasma**: atraviesas todo. **Creativo**: chocas con las paredes y puedes **Andar** o **Volar**, **Saltar**, **Agacharse**, **Subir** y **Bajar**.
- **Ajustes del paseo**: sensibilidad, campo de visión (**Normal**, **Gran angular**, **Ojo de pez**), balanceo al andar y vibración.
- **Esconder todo (para una captura)** quita los mandos; toca la pantalla para volver a verlos.
- **Salir del paseo** vuelve a la vista normal.

## Datos y planos

Las pestañas: **Proyecto** (datos del proyecto y revisiones), **Láminas** (cada lámina con su cajetín y sus vistas; **Todas las láminas en un PDF**), **Plantas** (también **Por nivel, sacadas del modelo**), **Cortes y alzados**, **Tablas** (las tablas de planificación del archivo) y **Vistas**. Al tocar un elemento del modelo ves su ficha: categoría, familia, tipo, nivel, materiales y demás propiedades.

## Puntos y superficies de Civil 3D

Un LandXML o un archivo de puntos de Civil 3D (.txt o .xml) también se abre en el visor 3D.

## Sin internet

Funciona sin conexión.

## Privacidad

El modelo se lee y se dibuja en el teléfono.

## Cómo funciona por dentro

PinDesk lee el IFC con su propio lector y convierte los Revit a IFC dentro del teléfono antes de abrirlos. El modelo se prepara una vez y se guarda en caché, así que la segunda vez abre mucho más rápido. El dibujo usa la tarjeta gráfica del teléfono y se adapta a su potencia; las plantas y cortes se calculan cortando el modelo por el plano de cada vista.
