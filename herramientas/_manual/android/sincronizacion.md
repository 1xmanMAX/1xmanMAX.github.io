# Sincronización

Ten los mismos chats, lienzos y archivos en el teléfono, la tablet y el PC, por tu Wi‑Fi y sin cuenta.

## Para qué sirve

Para empezar algo en el teléfono y seguirlo en el PC, o al revés. Tus aparatos forman un **grupo** y se pasan lo que cambió directamente por la Wi‑Fi, sin pasar por ningún servidor. También puedes compartir un chat con otras personas o mandar algo suelto a un aparato cercano.

## Cómo se usa

1. Toca **Sincronizar** en la cabecera de la pantalla principal. (captura: la pantalla Sincronizar con «Enviar o recibir» y «Tus aparatos»)
2. En el primer aparato, toca **Añadir** › **Crear un grupo**. Luego **Añadir otro aparato** y **Toca para ver el código**: sale un código y su QR.
3. En el otro aparato (con PinDesk abierto y en la misma Wi‑Fi): **Sincronizar** › **Añadir** › **Unirme con un código**. Lee el QR con la cámara o escribe el **Código**, y toca **Unirme**. (vídeo: unir un segundo teléfono al grupo leyendo el QR, 8–10 s)
4. Ya estáis **Dentro del grupo**. Toca **Sincronizar con todos** o **Sincronizar con** un aparato concreto.
5. La primera vez, elige **¿Qué sincronizar?**: lo marcado queda igual en los dos. Toca **Sincronizar** y espera a «Al día con…».

## Qué ves antes de sincronizar

Cada cosa sale con su estado: **En los dos**, **Solo en uno**, **Más reciente**, **Anterior** o **Igual en los dos**. Si algo se borró en un aparato, PinDesk te avisa antes («Se borrará AQUÍ, porque se borró en…») y puedes desmarcarlo para dejarlo.

- **Juntar**: lo que cambió en los dos se junta (figura a figura, celda a celda, párrafo a párrafo). Si los dos tocaron lo mismo, gana el último cambio.
- **Lo mío manda**: en una sola dirección, lo de este aparato pisa al otro.

Solo viajan los cambios: de un plano anotado, la raya nueva y no el plano entero.

## Sincronizar en segundo plano

Activa **Sincronizar en segundo plano** en la pantalla Sincronizar para que lo nuevo siga pasando a tus aparatos y chats compartidos aunque salgas de la app. Verás la notificación «PinDesk sincroniza en segundo plano».

## Enviar o recibir algo suelto

Para pasar un archivo a un aparato sin unirlo al grupo:

1. En **Enviar o recibir**, toca **Recibir** en el aparato que lo va a recibir.
2. En el otro, toca **Enviar** (o, al compartir un archivo, **Enviar por Wi‑Fi a mis aparatos**) y elige el aparato.

## Chats compartidos con otras personas

Un chat compartido es un chat que ven y escriben varias personas. Quien entra recibe **ese chat y nada más**.

- Para invitar: en las acciones del chat, toca **Personas** y enseña el código o el QR.
- Para entrar: toca **Unirse a un chat compartido** en Sincronizar (o el «+» de la lista de chats) y lee el QR o escribe el código.
- **Por dónde va**: **Red local** (se sincroniza cuando estáis en la misma Wi‑Fi) o **Nube** (lo que subes lo bajan los demás desde donde estén).

## Tu propia nube

Si tienes tu propio servidor de PinDesk, los chats compartidos que eliges «Nube» van por él y se ven también en la web. En **Sincronizar › Nube** escribe la **Dirección de la web** (tiene que empezar por https://) y la **Llave del aparato** que te da la web al dar de alta este aparato, y toca **Probar**. Los chats personales siguen por la red local.

## Papelera, copias y versiones

- **Papelera** (en Sincronizar): lo que borras se guarda unos días en cada aparato que lo tenía; **Restaurar** lo devuelve a todos.
- **Copias de seguridad** (en las acciones de un chat de proyecto): **Versiones anteriores** muestra cómo estaba el proyecto antes de cada envío recibido y de cada sincronización; **Volver a esta copia** no borra lo que hiciste después. **Proyectos borrados** los recupera enteros y **Lienzos sin proyecto** te deja **Devolver** un lienzo a su proyecto.

## Con el PC

PinDesk para Windows se une al mismo grupo de la misma forma, con el código o el QR. Desde el PC también puedes usar el teléfono como cámara: ver [Integraciones con otras apps](integraciones.md).

## Si algo falla

| Mensaje | Qué hacer |
|---|---|
| «No se pudo llegar a…» | Comprueba que el otro aparato está en la misma Wi‑Fi y con PinDesk abierto. |
| «… no aceptó la conexión: ¿tiene el mismo código de grupo?» | Los dos aparatos no están en el mismo grupo: vuelve a unir uno. |
| «El reloj de… va N min adelantado» | Activa «fecha y hora automáticas» en los dos aparatos. |
| «Se cortó la conexión…» | Lo que ya se pasó está bien: vuelve a sincronizar para terminar. |

Si la red no deja que los aparatos se encuentren, usa **Conectar con una dirección** y escribe la que sale en el otro aparato («La de este aparato»).

## Sin internet

La sincronización entre tus aparatos no usa internet: solo la Wi‑Fi de casa o de la oficina, aunque el router no tenga salida a internet. Los chats compartidos por **Nube** necesitan internet.

## Privacidad

Nada pasa por servidores de PinDesk: los aparatos hablan directamente entre sí en tu red. Todo lo que pasa por la Wi‑Fi va cifrado con la clave del grupo, y el código del grupo nunca viaja: un aparato con otro código no consigue descifrar nada. Con tu propia nube, los chats compartidos que eliges van solo a tu servidor.

## Cómo funciona por dentro

Los aparatos se buscan en la red local y, al conectarse, cada uno saca de la clave del grupo una clave nueva para esa conversación; todo viaja cifrado con AES‑GCM, que además comprueba que el otro es del grupo. Cada lienzo, nota o archivo tiene un código único que no cambia, así se sabe qué es lo mismo en los dos aparatos. Se comparan las versiones, se mandan solo las diferencias y, si los dos cambiaron algo, se juntan los cambios pieza a pieza. Antes de recibir nada se guarda una copia, para poder volver atrás.
