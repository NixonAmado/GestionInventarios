# Product backlog: historias de usuario

Estado: **33 historias aceptadas** (2026-12-29); diagramas al dia (2026-12-28), sin preguntas abiertas.

## Como leerlo
- **Historia** = Como `<rol>` quiero `<accion>` para `<beneficio>`. Describe la necesidad; el como vive en los demas documentos de diseno.
- **CA** = criterios de aceptacion: condiciones verificables que dicen si la historia cumple. Cada uno sera al menos una prueba.
- **Prioridad** (MoSCoW): Must = sin esto no se lanza; Should = hay alternativa temporal; Could = si sobra tiempo; Won't = fuera de v1.
- **Traza** = flujo de [02-flujos.drawio](02-flujos.drawio) y ruta de [05-endpoints.md](05-endpoints.md).
- **Pantalla** = wireframe que la historia necesita.

## Resumen
| ID | Historia | Rol | Prioridad | Sprint | Pantalla | Estado |
|---|---|---|---|---|---|---|
| US-01 | Iniciar y mantener sesion | Todos | Must | 1 | Login | Aceptada |
| US-02 | Cerrar sesion | Todos | Must | 1 | Perfil | Aceptada |
| US-03 | Gestionar usuarios | Admin | Must | 4 | Usuarios | Aceptada |
| US-29 | Cambiar clave temporal | Todos | Must | 4 | Cambio de clave obligatorio | Aceptada |
| US-04 | Crear producto y variantes | Admin | Must | 1 | Formulario de producto | Aceptada |
| US-05 | Consultar catalogo y disponibilidad | Todos | Must | 1 | Catalogo, Detalle de producto | Aceptada |
| US-33 | Compartir catalogo con lo disponible | Admin, Vendedora | Should | 4 | Catalogo, Compartir catalogo | Aceptada |
| US-06 | Editar o desactivar producto | Admin | Should | 4 | Formulario de producto | Aceptada |
| US-07 | Ingresar mercancia | Admin | Must | 1 | Ingreso de mercancia | Aceptada |
| US-08 | Imprimir etiquetas QR | Admin, Vendedora | Must | 1 | Etiquetas | Aceptada |
| US-09 | Identificar prenda por QR | Admin, Vendedora | Must | 1 | Escaner | Aceptada |
| US-10 | Registrar venta directa | Admin, Vendedora | Must | 1 | Carrito, Cobro | Aceptada |
| US-30 | Registrar ventas en lote | Admin, Vendedora | Should | 5 | Ventas en lote | Aceptada |
| US-11 | Crear separado o contraentrega | Admin, Vendedora | Must | 2 | Carrito, Datos de clienta | Aceptada |
| US-12 | Registrar abono | Admin, Vendedora | Must | 2 | Detalle de orden, Abono | Aceptada |
| US-32 | Adjuntar comprobante de pago | Admin, Vendedora | Should | 4 | Abono, Detalle de orden | Aceptada |
| US-13 | Entregar separado o contraentrega | Admin, Vendedora | Must | 2 | Detalle de orden, Entrega | Aceptada |
| US-14 | Consultar ordenes y saldos | Todos | Must | 2 | Lista de ordenes, Detalle de orden | Aceptada |
| US-31 | Reasignar ordenes | Admin | Should | 4 | Lista de ordenes, Reasignacion | Aceptada |
| US-15 | Anular separado sin abonos | Admin, Vendedora | Must | 3 | Anulacion | Aceptada |
| US-16 | Solicitar anulacion o devolucion con reembolso | Admin, Vendedora | Must | 3 | Solicitud de anulacion | Aceptada |
| US-17 | Aprobar solicitudes y confirmar la devolucion | Admin, Vendedora | Must | 3 | Bandeja de solicitudes, Confirmar devolucion | Aceptada |
| US-18 | Retirar una solicitud | Vendedora | Should | 5 | Bandeja de solicitudes | Aceptada |
| US-19 | Registrar cambio de talla | Admin, Vendedora | Must | 3 | Cambio de talla | Aceptada |
| US-20 | Revisar prenda devuelta | Admin, Vendedora | Must | 3 | Prendas en revision | Aceptada |
| US-21 | Vender a revendedora | Admin, Vendedora | Should | 4 | Carrito, Selector de revendedora | Aceptada |
| US-22 | Consultar mis compras | Revendedora | Should | 4 | Lista de ordenes, Detalle de orden | Aceptada |
| US-23 | Ajustar inventario | Admin | Must | 4 | Conteo, Ajuste de stock | Aceptada |
| US-24 | Registrar merma o dano | Admin | Should | 4 | Ajuste de stock | Aceptada |
| US-25 | Consultar kardex | Admin | Should | 5 | Kardex | Aceptada |
| US-26 | Consultar reporte de ventas y margen | Admin | Should | 5 | Reporte de ventas | Aceptada |
| US-27 | Consultar mis ventas | Vendedora | Could | 5 | Mis ventas | Aceptada |
| US-28 | Configurar parametros del negocio | Admin | Could | 5 | Parametros | Aceptada |

### Objetivo de cada sprint
Cada sprint entrega algo utilizable de punta a punta (BD + API + app), no una capa suelta.

| Sprint | Objetivo |
|---|---|
| 1 | Cargar mercancia, etiquetarla y registrar una venta de contado |
| 2 | Separar prendas, cobrar abonos y entregar |
| 3 | Resolver anulaciones, devoluciones y cambios de talla |
| 4 | Sumar vendedoras y revendedoras, y corregir inventario |
| 5 | Agilizar horas pico, medir el negocio y ajustar parametros |

En los sprints 1 a 3 las cuentas necesarias se cargan con datos semilla; US-03 lo reemplaza.

## Epica A. Acceso y usuarios

### US-01 Iniciar y mantener sesion
Como usuario quiero entrar con mi correo y clave y seguir conectado para no autenticarme en cada uso.
- Dado un usuario activo, cuando ingresa credenciales correctas, entonces entra y ve solo las opciones de su rol.
- Dado un correo inexistente o una clave incorrecta, entonces recibe el mismo mensaje de error en ambos casos.
- Dado un access token vencido y un refresh token vigente, cuando hace una accion, entonces la sesion se renueva sin pedir la clave.
- Dado un refresh token ya usado, cuando se intenta reutilizar, entonces se cierran todas las sesiones de ese usuario.
- Dado un usuario inactivo, cuando intenta entrar, entonces se le niega el acceso.
- Dado un usuario con sesion abierta, cuando el Admin lo desactiva, entonces su siguiente peticion se rechaza (401), no puede renovar la sesion y la app lo lleva al login.

Traza: secuencia 2; `POST /auth/login`, `POST /auth/refresh`, `GET /users/me`.

### US-02 Cerrar sesion
Como usuario quiero cerrar sesion para que nadie use mi cuenta en ese dispositivo.
- Cuando cierra sesion, entonces su refresh token queda revocado y la app vuelve al login.
- Las sesiones en otros dispositivos siguen activas.

Traza: `POST /auth/logout`.

### US-03 Gestionar usuarios
Como Admin quiero crear, editar y desactivar vendedoras y revendedoras para controlar quien accede.
- Cuando crea un usuario, entonces indica nombre, correo y rol (vendedora o revendedora; Admin solo si quien lo crea es el root).
- Solo el root gestiona cuentas Admin: crearlas, dar o quitar el rol, desactivarlas y restablecer su clave; otro Admin recibe 403.
- El usuario creado queda con una clave temporal aleatoria, que se muestra una sola vez al Admin, y obligado a cambiarla (US-29).
- Cuando marca el cambio de clave de un usuario, entonces se genera una nueva clave temporal, se cierran sus sesiones y debe cambiarla al entrar.
- Dado un correo ya registrado, entonces se rechaza el alta.
- Cuando desactiva un usuario, entonces este ya no puede entrar y sus ordenes se conservan.
- La desactivacion corta de inmediato todas sus sesiones abiertas (US-01).
- En la ficha de una vendedora puede permitir o quitar que vea sus ventas (US-27); rige de inmediato, sin cerrar su sesion.
- Los perfiles Admin y Admin root llevan una insignia con texto e icono propios, en el perfil y en la lista de usuarios; el root ademas lleva un borde de color.
- El Admin root no se puede desactivar ni perder el rol, ni por si mismo ni por otro Admin.
- Dado un usuario sin rol Admin, cuando intenta gestionar usuarios, entonces recibe 403.

Traza: `GET/POST /users`, `PATCH /users/{id}`, `POST /users/{id}/password-resets`.

### US-29 Cambiar clave temporal
Como usuario quiero definir mi propia clave al entrar con una temporal para que solo yo la conozca.
- Dado un usuario nuevo o con cambio marcado por el Admin, cuando entra, entonces ve un panel que no deja avanzar hasta cambiar la clave.
- Mientras el cambio este pendiente, la API rechaza (403) cualquier otra operacion, salvo consultar su perfil y cerrar sesion.
- La clave nueva no puede ser igual a la temporal.
- La clave del root no se restablece desde la app: se recupera con un comando en el servidor, que genera una clave temporal, cierra sus sesiones y lo obliga a cambiarla al entrar.
- Cuando la cambia, entonces continua a la app y el panel no vuelve a aparecer, salvo que el Admin lo marque otra vez.

Traza: `PUT /users/me/password`.

## Epica B. Catalogo e ingreso

### US-04 Crear producto y variantes
Como Admin quiero registrar un estilo con sus tallas y colores para poder ingresarlo y venderlo.
- El producto lleva codigo de estilo unico, nombre, genero (dama, caballero, nina, nino), categoria, precio base y precio mayorista.
- Puede tener varias fotos, todas opcionales; el Admin las ordena y la primera es la principal.
- Cada foto puede indicar su color, elegido entre los colores del producto; sin color, sirve para cualquiera.
- Al agregar una foto, la app muestra como debe ser, con un ejemplo correcto y tres por evitar: vertical 3:4, prenda completa y centrada, buena luz y fondo liso.
- Tome la foto o la elija de la galeria, la ajusta a 3:4 con un marco que indica donde debe quedar la prenda; toda foto se guarda en esa proporcion.
- Dada una foto de menos de 900 px de ancho, entonces la app avisa que puede verse borrosa y deja guardarla.
- La app reduce la foto antes de enviarla, igual que un comprobante (US-32).
- El Admin puede quitar una foto; el producto y su historial no cambian.
- Dado un codigo de estilo existente, entonces no se duplica y se ofrece agregarle variantes.
- Cuando crea una variante, entonces nace sin prendas; el QR es de cada prenda, no de la variante.
- Dada una talla y color que ya existen en el producto, entonces no se crea otra variante: se avisa y se ofrece ingresar mercancia a la existente.
- Categoria, talla y color se eligen de listas; no se escriben libres.
- Las tallas se agrupan en adulto y nino, y se ofrecen segun el genero del producto, en su orden (S, M, L; 2, 4, 6), no alfabetico.
- Cuando falta un valor, entonces el Admin lo agrega desde el mismo formulario; en tallas indica ademas el grupo y la posicion.
- Dado un valor que ya existe, aunque cambien mayusculas o espacios al inicio o al final, entonces no se duplica.
- Cuando el Admin retira un valor, entonces deja de ofrecerse y los productos que lo usan lo conservan.

Valores iniciales: tallas de adulto S, M, L, XL, XXL; de nino 2, 4, 6, 8, 10, 12, 16.

Traza: flujo 4; `POST /products`, `POST /products/{id}/variants`, `POST /products/{id}/photos`, `PATCH/DELETE /product-photos/{id}`, `GET/POST /sizes`, `/colors`, `/categories`.

### US-05 Consultar catalogo y disponibilidad
Como usuario quiero buscar prendas y ver tallas disponibles para responder rapido a una clienta.
- Puede buscar por nombre o codigo de estilo.
- Puede filtrar por genero, categoria, talla, color y "solo con disponible"; los filtros se combinan y cada uno reduce el resultado.
- Dados los filtros talla M y "solo con disponible", entonces solo aparecen productos con disponible en talla M, no en otra talla.
- Ve cuantos resultados quedan y puede quitar un filtro o limpiarlos todos.
- El detalle muestra las variantes con su stock disponible.
- Admin y vendedora ven precio base y mayorista; la revendedora solo el mayorista.
- Costo y margen solo los recibe el Admin, tambien en la respuesta de la API.

Traza: `GET /products`, `GET /products/{id}`.

### US-33 Compartir catalogo con lo disponible
Como vendedora quiero enviar en una sola imagen los estilos que hay disponibles para que la clienta elija sin pedir foto por foto.
- Parte de los filtros del catalogo (US-05): dados nino y talla 6, entonces la imagen trae solo los estilos con prendas disponibles en talla 6.
- Las fotos son lo principal: la imagen es vertical y con hasta dos columnas; cuantos menos estilos trae, mas grande sale cada foto. Con 1, 4, 5 o 6 estilos ocupa la pantalla del celular (9:16); con 2 van una debajo de otra y con 3, una grande arriba y dos abajo.
- La foto se recorta al centro sin deformarse y sin entrar en el marco de la prenda (US-04); numero, nombre, codigo y precio van sobre ella en una franja angosta.
- Antes de compartir se puede abrir en grande, tal como la recibe el cliente.
- La imagen se arma en el momento con el stock actual; no se guarda en el sistema ni se actualiza despues de enviada.
- Cada estilo lleva numero, foto, nombre, codigo de estilo y precio; el numero solo vale para esa imagen y el codigo permite encontrar la prenda.
- La imagen muestra la marca del negocio, los filtros usados, la fecha y "sujeto a disponibilidad".
- Dado un estilo con un solo color disponible en esa talla, entonces no se usa la foto de un color agotado.
- Dado un estilo sin foto que sirva, entonces sale de ultimo, con su nombre y un cuadro vacio, y la app avisa antes de compartir.
- Maximo 6 estilos por imagen; dados 14, entonces salen 3 imagenes y la numeracion continua.
- El precio se muestra por defecto y se puede ocultar; puede elegir precio base o mayorista, nunca los dos en la misma imagen.
- Se comparte con las aplicaciones del celular (WhatsApp y otras); la app no envia el mensaje por su cuenta.
- Dado un filtro sin resultados, entonces no se puede compartir y la app lo indica.

Traza: `GET /products`; la imagen se arma en la app.

### US-06 Editar o desactivar producto
Como Admin quiero corregir datos y precios para mantener el catalogo al dia.
- Cuando cambia un precio, entonces las ordenes anteriores conservan el suyo.
- El stock no se puede editar desde esta pantalla.
- Un producto desactivado no se ofrece para nuevas ventas y conserva su historial.
- Un producto agotado o desactivado conserva sus fotos: puede volver a ingresar o llegar una devolucion. No se borran solas; el Admin quita las que no necesite.
- Los separados existentes de un producto desactivado siguen su curso: se pueden abonar, entregar o anular.

Traza: `PATCH /products/{id}`, `PATCH /product-variants/{id}`.

### US-07 Ingresar mercancia
Como Admin quiero registrar cantidades y costo por variante para tener stock vendible y conocer el margen.
- Cuando ingresa n unidades con su costo unitario, entonces se crean n prendas disponibles, cada una con su codigo unico y su costo, y queda registrado el movimiento StockIn.
- Puede ingresar varias variantes en un mismo registro, cada una con su cantidad y costo.
- Dada una linea con error, entonces no se guarda ninguna y se indica cual corregir.
- Dada una cantidad menor o igual a 0, entonces se rechaza.
- Las prendas y sus movimientos se guardan juntos o no se guarda ninguno.
- Antes de guardar ve un resumen con el total de prendas y el costo total, y confirma.
- Dado un ingreso con todas sus prendas aun disponibles, entonces el Admin puede anularlo completo con motivo obligatorio: las prendas dejan de estar disponibles y se registran movimientos contrarios, sin borrar los originales.
- Dado un ingreso con alguna prenda que ya no esta disponible, entonces no se puede anular y se indica cual; las cantidades se corrigen con ajustes (US-23).
- Puede marcar el ingreso como "Inventario inicial" para las prendas que ya existian antes del sistema; queda con un tipo de movimiento propio, distinto de una compra, y tambien ofrece sus etiquetas (US-08).
- El costo es obligatorio y mayor que 0; en inventario inicial puede ser aproximado.
- Antes de registrar una prenda suelta sin etiqueta, ve cuantas hay disponibles de esa variante y confirma que no es una de ellas; si lo es, se reimprime su etiqueta (US-09). La app lo pregunta al ingresar como "Inventario inicial" una variante que ya tiene disponibles.

Fuera de v1: corregir el costo de un ingreso que ya no se puede anular.

Traza: flujo 4; `POST /inventory/stock-ins`, `POST /inventory/stock-ins/{id}/voids`.

### US-08 Imprimir etiquetas QR
Como Admin quiero imprimir una etiqueta por cada prenda recibida para identificarla y seguirla de forma individual.
- Tras cualquier ingreso se ofrecen las etiquetas de todas las prendas recibidas, cada una con un QR distinto.
- La etiqueta muestra ademas producto, talla, color y un codigo corto legible, por si el QR no se puede leer.
- Cuando reimprime la etiqueta de una prenda, entonces conserva el mismo codigo; no se crea otra prenda.
- La vendedora solo puede reimprimir etiquetas de prendas existentes; las de mercancia nueva las imprime el Admin.
- Cada reimpresion registra quien la hizo y cuando.
- Se genera un PDF para hojas adhesivas, imprimible en una impresora normal.
- Toda prenda lleva su etiqueta QR pegada en la bolsa; es obligatoria.
- Al imprimir puede agregar una segunda parte desprendible, con el mismo QR y codigo corto, para las ventas en lote (US-30). Es opcional y viene apagada.
- El QR contiene solo el codigo de la prenda; la etiqueta no muestra precio.
- El codigo corto no usa caracteres que se confunden (0/O, 1/I/L).

Traza: flujo 4; `GET /inventory/stock-ins/{id}/labels`, `POST /product-units/{id}/label-reprints`.

### US-09 Identificar prenda por QR
Como vendedora quiero escanear la etiqueta para saber que prenda es y en que situacion esta.
- Dada una prenda disponible, entonces muestra producto, talla, color y precio, y permite venderla o separarla.
- Dada una prenda separada, entonces abre su orden con clienta, abonos y saldo, para cobrar o entregar.
- Dada una prenda vendida, entonces abre la orden en que se vendio, para un cambio o devolucion.
- Dada una prenda en revision o dada de baja, entonces lo indica y no permite venderla.
- Dada una prenda de una orden ajena, entonces la vendedora ve su situacion y el nombre de la vendedora que la registro ("Separada por Ana"), sin clienta, abonos ni saldo, que tampoco viajan en la respuesta de la API; el Admin ve todo.
- Dado un QR ilegible con el codigo corto visible, entonces puede escribir el codigo y continuar igual que si escaneara.
- Cuando escribe el codigo, entonces ve foto, producto, talla y color, y confirma que es la prenda antes de seguir.
- Dada una etiqueta sin QR ni codigo legibles, entonces la prenda no se puede vender ni separar hasta reimprimirla; se ubica buscando por producto, talla y color entre las prendas disponibles.
- Dado un codigo desconocido, entonces se avisa y no se agrega nada.

Traza: flujos 1, 2, 3 y 7; `GET /product-units/{code}`, `GET /product-units`.

## Epica C. Ventas y separados

### US-10 Registrar venta directa
Como vendedora quiero registrar una venta de contado para descontar el stock y dejar el pago asentado.
- Agrega cada prenda al carrito escaneandola o escribiendo su codigo; la misma prenda no se puede agregar dos veces.
- Dada una prenda que no esta disponible, entonces no se agrega y se indica su situacion.
- Cuando confirma, entonces la orden queda Completed, las prendas quedan vendidas y se registran pago y movimiento Sale.
- Dadas dos ventas simultaneas de la misma prenda, entonces solo una se registra y la otra recibe el aviso.
- Puede vender por debajo o por encima del precio de lista; en cada prenda se guardan el precio de lista y el precio de venta, y todo lo cobrado es ingreso del negocio.
- Puede dividir el pago entre varios metodos; la suma debe ser igual al total. Por defecto es un solo metodo.
- Dado un cobro que se reintenta (por ejemplo, tras una caida de red), entonces no se crea otra orden: se muestra la ya registrada.
- El canal de venta y el metodo de pago son obligatorios; los datos de la clienta son opcionales.
- Venta rapida para el local: tras escanear ve el total y cobra eligiendo solo el metodo de pago; el canal viene en "En persona" y clienta y cambio de precio quedan ocultos hasta que los abra.
- Al terminar se muestra el numero corto de orden.

Traza: flujo 1, secuencia 1; `POST /orders` (DirectSale) con identificador unico por intento de cobro.

### US-30 Registrar ventas en lote
Como vendedora quiero escanear juntas las etiquetas de lo ya vendido para no frenar la atencion en horas pico.
- Dada una prenda sin parte desprendible, entonces no entra al lote: se vende con venta rapida, escaneando su bolsa (US-10).
- Escanea varias etiquetas desprendidas e indica metodo de pago y descuento de cada una; puede agrupar las de una misma clienta en una orden.
- Ve el total por metodo de pago antes de confirmar, para compararlo con la caja.
- Dada una prenda que ya no esta disponible, entonces se aparta y las demas ventas se registran.
- La venta apartada queda en una lista de pendientes con prenda, precio, metodo de pago y motivo ("Separada por Ana"); no se pierde al cerrar la app y se puede reintentar cuando se resuelva.
- Dada una venta apartada que ya no se va a registrar (se devolvio el dinero, se llevo otra prenda, se escaneo por error), entonces se puede cerrar con motivo obligatorio: no cuenta como venta, sale de la lista y queda quien la cerro, cuando y por que.
- La vendedora ve sus ventas apartadas; el Admin ve las de todas y tambien las cerradas, con su motivo.
- Cuando se registra, entonces cuenta en la fecha en que se registra y para quien hizo la venta, aunque la registre el Admin.
- Dado que se cierra y se registra al mismo tiempo, entonces solo vale lo primero.

Traza: variante del flujo 1; `POST /orders`, una peticion por orden; `/set-aside-sales` para las apartadas.

### US-11 Crear separado o contraentrega
Como vendedora quiero reservar prendas para una clienta para que nadie mas las venda mientras paga.
- La opcion de separar esta a la vista al escanear, en el carrito y en el cobro ("Paga solo una parte"), sin volver a agregar las prendas.
- Agrega prendas igual que en US-10; se reserva la prenda exacta que se escanea, no una unidad cualquiera de la variante.
- Cuando confirma, entonces las prendas pasan de disponible a separada y la orden queda InProgress.
- Dada una prenda que ya no esta disponible, entonces no se crea la orden y se indica cual.
- Exige el nombre de la clienta; el telefono es opcional. La direccion es opcional en un separado y obligatoria en contraentrega.
- Dada una orden sin telefono, entonces el detalle no muestra el boton de llamar.
- El abono inicial es opcional: puede separar sin abono desde la misma pantalla de datos, sin pasar por el cobro. Si abona, no supera el total; en contraentrega es 0.
- Dado un registro que se reintenta, entonces no se crea otra orden: se muestra la ya registrada.
- Un separado no vence solo: se anula a mano (US-15) y la lista de ordenes avisa los que llevan mas tiempo sin abonos (US-14).

Traza: flujo 2; `POST /orders` (LayawayOrCod).

### US-12 Registrar abono
Como vendedora quiero registrar pagos parciales para que el saldo este siempre al dia.
- Dado un monto mayor que 0 y hasta el saldo, entonces se registra con metodo, fecha y quien cobro.
- Cada abono, incluido el inicial, tiene un solo metodo de pago; si la clienta paga con dos, se registran dos abonos.
- Dado un monto mayor que el saldo, o menor o igual a 0, entonces se rechaza.
- Cuando el saldo llega a 0, entonces la orden queda pagada, pero sigue InProgress hasta la entrega.
- Una vendedora no puede abonar a ordenes ajenas (404); el Admin si.
- Acepta abonos toda orden con saldo, incluida la compra a credito de una revendedora ya Completed; una orden Voided no.
- Dado un abono que se reintenta, entonces no se registra dos veces: se muestra el ya registrado.
- Antes de confirmar ve el monto y el saldo que quedaria.
- Dado un abono mal digitado, entonces solo el Admin lo corrige: se agrega un pago contrario con motivo, sin editar el original, y se registra el correcto.
- La correccion queda marcada como tal y enlazada al abono original; no cuenta como reembolso, porque no sale dinero de la caja.
- Dada una orden ya entregada, cuando la correccion le deja saldo, entonces sigue Completed con saldo pendiente y la app lo advierte al Admin antes de confirmar.

Traza: flujo 2; `POST /orders/{id}/payments`, `POST /payments/{id}/corrections`.

### US-32 Adjuntar comprobante de pago
Como vendedora quiero guardar la foto del comprobante junto al pago para aclarar dudas sin buscar en chats.
- La foto es opcional en todo pago o devolucion de dinero; la app la sugiere cuando el metodo no es efectivo.
- El pago se guarda primero y la foto despues; dada una foto que falla, entonces el pago no se pierde y la foto se puede reintentar o adjuntar mas tarde.
- La app reduce la foto antes de enviarla; solo se aceptan imagenes y con un tamano maximo.
- La ven quienes pueden ver el pago: el Admin, la vendedora a cargo y la revendedora compradora; el enlace es temporal y nunca publico.
- Dada una foto equivocada, entonces solo el Admin la reemplaza y queda quien y cuando.
- El comprobante es un apoyo: no demuestra que el dinero llego a la cuenta.
- Depuracion: la foto se borra pasado un plazo desde que la orden queda cerrada, sin saldo ni devolucion pendiente; el plazo inicial es de 24 meses y el Admin lo configura (US-28). El pago nunca se borra y muestra "comprobante depurado" con la fecha.

Traza: `POST/PUT/GET /payments/{id}/receipt`.

### US-13 Entregar separado o contraentrega
Como vendedora quiero confirmar la entrega para cerrar la orden y sacar la prenda del inventario.
- Escanea cada prenda, o escribe su codigo, antes de entregar; dada una prenda que no es de la orden, entonces se avisa y no se entrega.
- Dado saldo 0 y todas las prendas verificadas, cuando confirma, entonces las prendas pasan de separadas a vendidas, se registra el movimiento Sale de cada una y la orden queda Completed.
- Dado saldo mayor que 0, entonces se rechaza y se muestra lo que falta.
- Puede cobrar el saldo y entregar desde la misma pantalla; pago y entrega se guardan juntos o no se guarda ninguno.
- En envios a domicilio puede verificar las prendas al despachar; siguen separadas hasta confirmar el pago y la entrega.
- La orden se entrega completa; no hay entregas parciales.
- Quedan registrados la fecha y quien entrego.
- Entregan la vendedora duena de la orden o el Admin; dada una orden ajena, entonces responde 404.
- Una orden ya entregada no se puede entregar otra vez; dado un reintento, entonces se muestra la entrega ya registrada.

Traza: flujo 2; `POST /orders/{id}/deliveries`, `POST /orders/{id}/dispatches`.

### US-14 Consultar ordenes y saldos
Como usuario quiero ver mis ordenes y lo que falta por cobrar para hacer seguimiento.
- Filtra por estado, tipo y fechas; Admin y vendedora buscan por numero corto o por nombre o telefono de la clienta, siempre dentro de las ordenes que pueden ver.
- Tiene dos filtros rapidos: "Con saldo" (cualquier estado menos Voided) y "Listas para entregar" (InProgress con saldo 0).
- La lista muestra cuantas ordenes hay y la suma de sus saldos segun los filtros, calculadas por la API.
- Se carga por paginas, con las mas recientes primero.
- El Admin puede filtrar por vendedora.
- El detalle muestra prendas, pagos y saldo; cada correccion aparece junto al abono que corrige y un cambio de talla enlaza la orden original con la nueva.
- En separados con saldo ve los dias desde el ultimo abono (o desde la creacion si no hay) y puede ordenar por los mas antiguos.
- El Admin ve todas; la vendedora, las que tiene a cargo (las que registro, salvo reasignacion, US-31); la revendedora, las que compro.
- Dada una orden ajena, entonces responde 404.

Traza: `GET /orders`, `GET /orders/{id}`, `GET /orders/by-number/{orderNumber}`.

### US-31 Reasignar ordenes
Como Admin quiero pasar ordenes de una vendedora a otra para que las clientas sigan atendidas si ella se va o no esta.
- El Admin decide si reasigna y cuando; no es obligatorio ni automatico. Lo que no reasigne lo atiende el.
- Cuando desactiva a una vendedora, entonces la app avisa cuantas ordenes abiertas o con saldo tiene a cargo y ofrece reasignarlas.
- Puede reasignar una o varias ordenes a la vez, solo a una vendedora activa o a un Admin; una orden Voided no se reasigna.
- Cuando reasigna, entonces la nueva vendedora ve y atiende la orden, y la anterior deja de verla (404).
- La venta cuenta para quien tiene la orden a cargo al completarse; reasignar una orden ya Completed no la mueve.
- Se conserva quien registro la orden, quien cobro cada pago y quien entrego.
- Queda registrado quien reasigno, cuando, de quien y a quien.

Traza: `POST /orders/reassignments`.

## Epica D. Anulaciones, devoluciones y cambios

### US-15 Anular separado sin abonos
Como vendedora quiero anular un separado que no se concretara para liberar las prendas.
- El motivo es obligatorio.
- Solo aplica si la clienta no tiene dinero abonado; cuando anula, entonces las prendas vuelven a disponible y la orden queda Voided.
- Dada una orden con abonos, entonces no se anula por aqui: se devuelve el dinero con US-16. El negocio nunca se queda con abonos de una venta que no se concreto.
- Dada una prenda ya despachada, cuando se anula, entonces pasa a revision y no a disponible.
- Anula quien tiene la orden a cargo o el Admin; una orden ya entregada se resuelve con US-16.
- Una orden Voided no admite mas cambios.

Traza: flujo 5; `POST /orders/{id}/voids`.

### US-16 Solicitar anulacion o devolucion con reembolso
Como vendedora quiero pedir la devolucion de dinero a una clienta para que el Admin la autorice.
- Exige motivo; el monto es todo lo pagado, lo calcula el sistema y no se escribe a mano.
- Mientras esta Pending, la orden y el stock no cambian, y no se puede abonar, entregar ni anular la orden.
- Dada una solicitud Pending en la orden, entonces no se crea otra y se muestra la existente.
- Si la crea un Admin, queda aprobada de inmediato y con traza.

Traza: flujos 5 y 6; `POST /orders/{id}/void-requests`.

### US-17 Aprobar solicitudes y confirmar la devolucion
Como Admin quiero autorizar cada devolucion y saber que el dinero se entrego para que ninguna clienta quede sin su dinero.
- Ve las pendientes con orden, motivo, monto y solicitante, primero las mas antiguas y con los dias que llevan esperando.
- La app muestra un contador de solicitudes por aprobar y otro de devoluciones aprobadas cuyo dinero falta entregar; se actualizan al abrir la app, al volver a ella y al refrescar.
- La vendedora ve en su bandeja si cada solicitud suya fue aprobada o rechazada, con el motivo del rechazo.
- Aprobar autoriza la devolucion, pero no la cierra: la orden queda con "devolucion pendiente" y no admite abonos ni entregas.
- Quien entrega el dinero (la vendedora a cargo o el Admin) lo confirma con metodo y fecha; entonces se registra el pago negativo.
- La orden queda Voided solo cuando la devolucion del dinero esta confirmada y, si la clienta ya tenia las prendas, tambien su recibo.
- La prenda que estaba separada vuelve a disponible al aprobar, aunque el dinero siga pendiente; la despachada o entregada pasa a revision cuando se recibe.
- Dada una prenda que se recibe sin su bolsa, entonces se elige de la orden y se reimprime su etiqueta, igual que en un cambio (US-19).
- Dada una devolucion pendiente, entonces aparece en la bandeja con los dias que lleva esperando.
- Dada una confirmacion que se reintenta, entonces no se registra otra devolucion.
- Cuando rechaza, entonces indica el motivo y la orden no cambia.
- La devolucion por un cambio con diferencia a favor (US-19) no se puede rechazar, solo aprobar: la clienta ya entrego su prenda.
- Una solicitud ya resuelta no se puede resolver de nuevo.
- Dada una orden sin nada pagado (compra a credito sin abonos), entonces no hay dinero por confirmar: al aprobar solo falta recibir las prendas.

Traza: flujo 6; `GET /void-requests`, `POST /void-requests/{id}/approve`, `POST /void-requests/{id}/reject`, `POST /void-requests/{id}/refunds`, `POST /void-requests/{id}/item-returns`, `GET /void-requests/summary`.

### US-18 Retirar una solicitud
Como vendedora quiero retirar una solicitud que ya no aplica para no hacer perder tiempo al Admin.
- La retira quien tiene la orden a cargo y solo si esta Pending; el Admin no la retira, la rechaza (US-17).
- Cuando la retira, entonces la orden vuelve a aceptar abonos y entrega, y se puede crear otra solicitud.
- Dada una solicitud ya aprobada, o una devolucion por cambio (US-19), entonces no se puede retirar.
- Dados un retiro y una aprobacion al mismo tiempo, entonces solo vale el primero y la otra persona recibe el aviso con el estado actual.

Traza: `POST /void-requests/{id}/cancel`.

### US-19 Registrar cambio de talla
Como vendedora quiero cambiar una prenda por otra para resolverle a la clienta sin anular la venta.
- Escanea la prenda devuelta, que debe estar vendida, y la prenda nueva, que debe estar disponible.
- Dada una prenda dentro del plazo y sin uso, entonces se permite el cambio; si no, se rechaza con el motivo.
- El plazo cuenta desde el dia en que la clienta se llevo la prenda (venta directa o entrega) y el Admin lo configura (US-28); la orden guarda su fecha limite en ese momento y un cambio posterior del plazo no la altera.
- Una prenda recibida en un cambio se puede volver a cambiar: su plazo empieza de nuevo el dia en que la clienta se la lleva, con la misma condicion de estar sin uso.
- Dada una prenda que vuelve sin su bolsa, entonces se busca la orden por numero, nombre o telefono, se elige la prenda entre las de esa orden y se confirma a la vista que es la misma; al terminar se reimprime su etiqueta, con el mismo codigo, para una bolsa nueva.
- Sin bolsa y sin encontrar la orden, entonces no hay cambio: no se puede comprobar la compra ni el plazo.
- Cuando confirma, entonces se crea una orden Exchange ligada a la original, la devuelta entra a revision y la nueva queda vendida.
- Si es el mismo producto en otra talla o color, entonces conserva el precio que pago y no hay diferencia.
- Si es otro producto, se compara lo que pago con el precio del nuevo: si cuesta mas, se cobra la diferencia al confirmar.
- Si cuesta menos, la clienta se lleva la prenda de una vez y la diferencia queda como devolucion pendiente: la aprueba el Admin y se cierra al confirmar que el dinero se entrego (US-17).
- Antes de confirmar un cambio con diferencia a favor, ve el monto que se le devolvera a la clienta; despues, esa devolucion no se rechaza ni se retira.
- Registra el cambio quien tiene la orden a cargo o el Admin.

Traza: flujo 3; `POST /orders/{id}/exchanges`.

### US-20 Revisar prenda devuelta
Como vendedora o Admin quiero revisar las prendas devueltas para volver a vender solo las que estan bien.
- Ve la lista de prendas en revision, con la orden de la que vienen y los dias que llevan.
- Escanea la prenda y la aprueba; entonces pasa a disponible con un movimiento ReviewApproval.
- Al aprobar puede escribir una nota con un detalle pequeno ("hilo suelto en la tira"); la ve quien escanee la prenda antes de venderla.
- Antes de aprobar confirma que la prenda esta en su propia bolsa: el QR identifica la bolsa, y una prenda guardada en la bolsa de otra dejaria mal el inventario.
- Al aprobar puede reimprimir la etiqueta, con el mismo codigo, si se dano o si quiere otra vez la parte desprendible; no es obligatorio.
- Dada una prenda danada, entonces no se aprueba: sigue en revision hasta que el Admin la de de baja (US-24).

Traza: flujo 3; `POST /inventory/review-approvals`, `GET /product-units`.

## Epica E. Revendedoras

### US-21 Vender a revendedora
Como vendedora quiero registrar una compra al por mayor, de contado o a credito, para cobrarla con precio mayorista.
- Se elige una revendedora activa y el precio sugerido es el mayorista, ajustable.
- El precio de lista que se guarda es el mayorista.
- Agrega cada prenda escaneandola, igual que en US-10; quedan vendidas de inmediato y la orden queda Completed, aunque tenga saldo por credito.
- A credito, el saldo se cobra con abonos (US-12).
- Dada una revendedora con deuda, cuando se le vende a credito, entonces antes de confirmar se ve cuanto debe y cuanto deberia con esta compra; es un aviso y no bloquea la venta.
- La vendedora ve solo el total de esa deuda, no las ordenes que registraron otras; el Admin ve todo.
- Dada una revendedora desactivada, entonces no se le puede vender, pero su deuda sigue visible y admite abonos.

Traza: flujo 7; `POST /orders` (ResellerSale), `GET /resellers`.

### US-22 Consultar mis compras
Como revendedora quiero ver mis compras y mi saldo para saber cuanto debo.
- Ve primero su deuda total y luego sus compras, solo donde es la compradora, con prendas, precio pagado y saldo.
- Cada pago muestra fecha, monto y metodo; una correccion aparece junto al pago que corrige, sin el motivo interno.
- No puede crear ni modificar ordenes.
- No ve costos, precio base ni ventas de terceros.

Traza: `GET /orders`, `GET /orders/{id}`.

## Epica F. Control de inventario y negocio

### US-23 Ajustar inventario
Como Admin quiero corregir descuadres de conteo para que el sistema coincida con lo fisico.
- Cuenta por variante (producto, talla y color): escanea las prendas que tiene a la mano y la app muestra cuales de las disponibles no aparecieron, con su codigo y fecha de ingreso.
- Contar no cambia nada por si solo: el Admin marca cada faltante como perdida, con motivo obligatorio, y se registra un movimiento ManualAdjustment.
- Solo se ajustan prendas disponibles; lo separado cambia por el flujo de su orden.
- Dada una prenda perdida que aparece, cuando el Admin la escanea y confirma, entonces vuelve a disponible con otro movimiento; el anterior se conserva.
- Dada una prenda que figura vendida o separada, entonces no se ajusta: se muestra su orden para aclararlo.
- Dada una prenda que cambio de estado durante el conteo, por ejemplo porque se vendio, entonces no se puede marcar como perdida y se indica su situacion.
- Una prenda que nunca estuvo en el sistema no se crea con un ajuste: se registra como ingreso, con su costo (US-07).

Traza: `POST /inventory/adjustments`.

### US-24 Registrar merma o dano
Como Admin quiero dar de baja prendas danadas para separar perdidas reales de errores de conteo.
- Escanea la prenda y la da de baja, con motivo obligatorio; queda un movimiento DamageLoss y no vuelve a estar a la venta.
- Se da de baja una prenda disponible, en revision o separada; una vendida no.
- Dada una prenda separada con otra igual disponible (mismo producto, talla y color), cuando el Admin la da de baja, entonces elige el reemplazo y la orden conserva precio, abonos y saldo.
- La baja y el reemplazo se guardan juntos: si uno falla, no queda ninguno.
- Dado un reemplazo que dejo de estar disponible, por ejemplo porque se vendio, entonces no se guarda nada y se pide elegir otro.
- Dada una prenda separada sin otra igual disponible, entonces queda en la orden marcada como danada y la orden no se puede entregar hasta reemplazarla o anularla con devolucion de los abonos (US-15, US-16).
- Cuando se anula una orden con una prenda marcada como danada, entonces esa prenda pasa a baja, no a disponible.

Traza: flujo 3; `POST /inventory/damage-losses`, `POST /orders/{id}/item-replacements`.

### US-25 Consultar kardex
Como Admin quiero ver los movimientos de una variante o de una prenda para explicar el stock actual y aclarar casos puntuales.
- Por variante: muestra cada movimiento con su efecto sobre las disponibles y cuantas quedaron despues de el.
- Por prenda: al escanear o escribir su codigo, muestra toda su historia, desde el ingreso hasta su situacion actual.
- Cada linea muestra tipo, codigo de la prenda, usuario, fecha y, si existen, motivo, nota y orden asociada.
- Filtra tambien por fechas y tipo de movimiento; las disponibles despues de cada movimiento se calculan con todos los movimientos, no solo con los filtrados.
- Separar una prenda resta de disponibles y anular el separado vuelve a sumar, aunque la prenda no salga del local.
- Se carga por paginas, con lo mas reciente primero.
- Los movimientos no se editan ni se borran.
- Dada una vendedora o revendedora, entonces la API le niega la consulta.

Traza: `GET /inventory/movements`.

### US-26 Consultar reporte de ventas y margen
Como Admin quiero ver ingresos, costo y margen por periodo para tomar decisiones de compra y precio.
- El ingreso es el precio de venta cobrado; no se descuenta ninguna ganancia de vendedora.
- El costo es el real de cada prenda vendida, el de su ingreso; margen = ingreso - costo.
- Una venta cuenta en la fecha en que se completa la orden; un separado con abonos no aparece hasta entregarse.
- Una venta a credito cuenta completa al completarse, aunque tenga saldo; lo pendiente se consulta en las ordenes con saldo (US-14).
- Dada una venta devuelta, entonces resta ingreso y costo en la fecha de la devolucion, no en la de la venta: un periodo ya revisado no cambia.
- Un cambio de talla quita de las ventas la prenda devuelta (precio y costo) y agrega la nueva, en la fecha del cambio; en el inventario el efecto es el contrario.
- Las bajas y perdidas van en una linea aparte, a su costo, sin mezclarse con el margen de las ventas.
- Filtra por fechas, vendedora, categoria y tipo de venta (clienta o revendedora).
- Ve las ventas por vendedora: prendas, total vendido, y cuanto vendio por encima y por debajo del precio de lista.
- Solo el Admin accede.

Traza: `GET /reports/sales`.

### US-27 Consultar mis ventas
Como vendedora quiero ver cuanto he vendido en un periodo para conocer mi aporte al negocio.
- Suma solo las ordenes que se completaron a su cargo (US-31).
- Ve prendas, total vendido y cuanto vendio por encima y por debajo del precio de lista; la pantalla aclara que es informativo, no dinero que se le deba.
- El total coincide con el que ve el Admin de ella en el reporte de ventas (US-26): es el mismo calculo.
- Dada una venta suya devuelta, entonces resta en sus ventas en la fecha de la devolucion, aunque la atienda otra persona.
- Filtra por fechas y al entrar muestra el mes actual; puede abrir el total y ver las ordenes que lo componen.
- No ve costos, margen ni ventas de otras vendedoras.
- El Admin decide, vendedora por vendedora, quien puede ver esta pantalla (US-03); viene permitido.
- Dada una vendedora sin ese permiso, entonces la opcion no aparece en su perfil y la API responde 403; sigue viendo las ordenes que tiene a cargo.
- No aplica a la revendedora: ella compra y consulta lo suyo en US-22, siempre visible.

Traza: `GET /reports/my-sales`.

### US-28 Configurar parametros del negocio
Como Admin quiero ajustar los plazos del negocio para adaptarlos sin tocar codigo.
- Dias para cambio de talla: solo enteros mayores o iguales a 0; rige para las prendas que se entreguen despues y lo ya entregado conserva su fecha limite. Con 0 no se aceptan cambios y la app lo indica.
- Meses que se guarda la foto de un comprobante (US-32): solo enteros mayores o iguales a 12; rige para todas las fotos. Si se reduce, la app avisa que se borraran fotos antes de lo previsto y que no se recuperan.
- Antes de guardar, la app muestra el valor anterior y el nuevo y pide confirmar.
- Queda quien lo cambio, cuando, y los valores anterior y nuevo.
- Solo el Admin accede.

Traza: `GET /app-settings`, `PUT /app-settings/{key}`.

## Fuera de v1 (Won't)
- Pedidos creados por la revendedora.
- Entregas parciales de una orden.
- Tope de credito por revendedora.
- Conteo guiado de todo el local.
- Proceso automatico que depura comprobantes: la regla queda definida y se construye antes de que venza el primero.
- Notificaciones push de solicitudes.
- Visibilidad y cobro por punto de venta (`store_id`).
- Integraciones externas con auditoria en `integration_logs`.

## Definition of Ready (entra al sprint)
- Rol, beneficio y criterios de aceptacion claros.
- Sin preguntas abiertas que la bloqueen.
- Wireframe y endpoint definidos.
- Cabe en un sprint; si no, se divide.

## Definition of Done (se da por terminada)
- Todos los criterios de aceptacion cumplidos y con prueba.
- Rol y propiedad del recurso validados en la API, no solo en la app.
- Migracion incluida si cambia el esquema.
- Sigue [00-estandares.md](00-estandares.md) y no expone datos ocultos para el rol.
- Diseno actualizado si cambio una decision.

## Preguntas abiertas
Ninguna por ahora.
