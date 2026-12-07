# Lectores de documentos

Abre PDF, Word, PowerPoint, EPUB, Excel, Markdown y HTML en visores sin bordes que se pueden anotar y leer en voz alta.

## Para qué sirve

PinDesk abre tus documentos en un visor propio que flota como un pin, con una barra común a todos: leer, anotar con las herramientas del lienzo, buscar, imprimir por marcos y escuchar el texto en voz alta con la palabra resaltada.

## Cómo se usa

1. Abre el documento desde su mensaje en el chat, con **Abrir documento…** en el menú de la barra o arrastrándolo a PinDesk.
2. Lee con la rueda o las flechas. ⌘F busca en el documento.
3. Pulsa **A** (o **Anotar (A)** en el riel lateral) para dibujar encima con las herramientas del lienzo.
   (vídeo: anotar un PDF con el resaltador y volver a leer)
4. Pulsa **L** para **Leer en voz alta**; la palabra que suena se resalta. **D** activa **Desplazar sola**.
5. **M** pone un marcador; ⌘1…9 salta a él.
6. **⎋** sale de pantalla completa o cierra el visor.

## Qué formatos abre

- **PDF, Word y PowerPoint** paginados, y **EPUB** y Word en modo de lectura que se adapta al ancho.
- **Excel y CSV**: se abren para ver; el lápiz trae la barra de fórmulas y el formato (negrita, colores, número, moneda, porcentaje, fecha…). El archivo original no cambia: lo editado queda en el chat como tabla.
- **Markdown**: leer o escribir, con comentarios, buscar y voz.
- **HTML**.
- **ZIP**: se abre como una mini carpeta; **Sacar todo…** lo descomprime.

## El riel lateral

**Anotar (A)**, **Poner un marcador (⌘M)** y **Marcos para imprimir (I)**: dibuja recuadros sobre la página y ⌘P imprime solo esos marcos. También puedes imprimir el documento entero.

## Más opciones

- **Negativo (N)** y **Modo oscuro** para leer de noche.
- **Presentar (F5)** en PowerPoint.
- **Cambiar el nombre (F2)**, **Imprimir…**, **Mostrar en el Finder** y **Compartir…**.
- **Aligerar** un PDF pesado: PinDesk lo comprime y te dice cuánto ha ahorrado. Los PDF cifrados no se tocan.

## Sin internet

Los visores y la lectura en voz alta con las voces del Mac funcionan sin conexión. Si falta la voz de un idioma, PinDesk te indica dónde instalarla: **Ajustes del Sistema › Accesibilidad › Contenido leído**.

## Privacidad

Tus anotaciones se guardan junto al documento en la carpeta del proyecto, nunca dentro del archivo original.

## Cómo funciona por dentro

Los PDF se muestran con PDFKit, el lector de Apple. Word, PowerPoint y EPUB los descompone el núcleo en Rust (el mismo que en Windows) y el Mac los dibuja midiendo las letras con Core Text. La tinta de cada página se guarda aparte, con el mismo formato que Windows y Android, así que lo anotado en el móvil aparece en el Mac.
