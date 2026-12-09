# Imágenes, vídeo, audio y ZIP

Ve fotos y anótalas, reproduce vídeos con gestos, escucha audios y abre carpetas ZIP.

## Para qué sirve

Para todo lo que no es un documento: fotos que quieres marcar, vídeos de una clase, música o audios, y archivos ZIP que traen varios archivos dentro (por ejemplo, un plano con sus referencias).

## Cómo se usa

1. Toca una foto en un chat. Se abre en el lienzo, lista para anotar encima. ![Una foto de una pared con la grieta rodeada y el texto «Revisar fisura»](foto:lienzo-foto/038)
2. Toca un vídeo. Toca la pantalla para pausar o seguir. (vídeo: avanzar un vídeo deslizando a un lado y subir el volumen, 6–8 s)
3. Toca un audio para reproducirlo en el propio chat.
4. Toca un ZIP. Se abre su carpeta («ZIP · N archivos»); toca cualquier archivo para abrirlo en su visor. ![La carpeta Practica3 del ZIP con Calculos, Fotos, Teoria, el acta y el LEEME](foto:zip-carpeta/003)

## Imágenes

```escena lienzo-foto
alt: Una foto de una pared con una grieta se abre desde el chat; se rodea la grieta con una nube de revisión roja, se dibuja una flecha y se escribe «Revisar fisura».
pie: Una foto del chat se abre lista para anotar; la original no se toca.
```

Formatos: .png, .jpg, .jpeg, .webp, .gif, .bmp, .heic y .heif. Una foto se abre en el editor de lienzos con todas las herramientas de [Dibujo y anotación](lienzo-y-cuadernos.md). Lo que dibujes se guarda aparte; la foto original no se toca.

## Vídeo

Formatos: .mp4, .m4v, .3gp, .webm, .mkv y .mov.

| Gesto | Qué hace |
|---|---|
| Tocar | Pausa o sigue |
| Deslizar a los lados | Avanza o retrocede |
| Deslizar arriba o abajo en la mitad izquierda | Brillo |
| Deslizar arriba o abajo en la mitad derecha | Volumen |
| Mantener pulsado | A doble velocidad mientras lo sostienes |

## Audio y música

Las notas de voz y los audios se reproducen en el chat, con una barra compacta de lo que suena que te sigue por la app. Con **Música** (en el clip) puedes guardar una canción con su letra y verla como karaoke. Ver [Voz, reuniones y clases](voz-y-dictado.md).

## Carpetas ZIP

```escena zip-carpeta
alt: Se abre la entrega de la práctica en ZIP: arriba «ZIP · 5 archivos» y su árbol de carpetas; se entra en Teoria y se toca el PDF, que se abre en el visor.
pie: Un ZIP se abre como carpeta: navega por ella y abre cada archivo con su visor, sin descomprimir nada a mano.
```

Un ZIP del chat se abre como una carpeta solo para mirar: su árbol de carpetas y archivos. Cada archivo se abre con su visor, y lo que necesita (por ejemplo, las referencias de un plano o su ortofoto) se saca a su lado para que funcione. Si el ZIP es un eTransmit de AutoCAD, arriba sale su **Plano principal**. Por seguridad, los archivos con rutas peligrosas no se muestran.

## Lienzos sueltos y modelos .obj

Un archivo .excalidraw se abre en el editor de lienzos y un .obj en el [croquis 3D](croquis-3d.md).

## Otros archivos

Si PinDesk no sabe abrir un archivo, te ofrece **Abrir con otra app** o guardarlo.

## Sin internet

Todo funciona sin conexión.

## Privacidad

Las fotos, vídeos y ZIP se abren en tu teléfono. Lo que sacas de un ZIP se guarda en una caché temporal y no viaja.

## Cómo funciona por dentro

PinDesk elige el visor de cada archivo por su extensión y, si no la tiene, mirando sus primeros bytes. Las fotos se abren como fondo de un lienzo, así la anotación se guarda aparte y viaja a tus aparatos. De un ZIP solo se saca a la caché lo que abres y lo que ese archivo necesita para verse bien.
