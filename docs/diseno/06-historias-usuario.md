# Product backlog: historias de usuario

Estado: **32 historias aceptadas** (2026-12-27); quedan preguntas abiertas y diagramas por alinear.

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
- Cuando crea un usuario, entonces indica nombre, correo y rol (vendedora o revendedora).
- El usuario creado queda con una clave temporal aleatoria, que se muestra una sola vez al Admin, y obligado a cambiarla (US-29).
- Cuando marca el cambio de clave de un usuario, entonces se genera una nueva clave temporal, se cierran sus sesiones y debe cambiarla al entrar.
- Dado un correo ya registrado, entonces se rechaza el alta.
- Cuando desactiva un usuario, entonces este ya no puede entrar y sus ordenes se conservan.
- La desactivacion corta de inmediato todas sus sesiones abiertas (US-01).
- El Admin root no se puede desactivar ni perder el rol, ni por si mismo ni por otro Admin.
- Dado un usuario sin rol Admin, cuando intenta gestionar usuarios, entonces recibe 403.

Traza: `GET/POST /users`, `PATCH /users/{id}`, `POST /users/{id}/password-resets`.

### US-29 Cambiar clave temporal
Como usuario quiero definir mi propia clave al entrar con una temporal para que solo yo la conozca.
- Dado un usuario nuevo o con cambio marcado por el Admin, cuando entra, entonces ve un panel que no deja avanzar hasta cambiar la clave.
- Mientras el cambio este pendiente, la API rechaza (403) cualquier otra operacion, salvo consultar su perfil y cerrar sesion.
- La clave nueva no puede ser igual a la temporal.
- Cuando la cambia, entonces continua a la app y el panel no vuelve a aparecer, salvo que el Admin lo marque otra vez.

Traza: `PUT /users/me/password`.

## Epica B. Catalogo e ingreso

### US-04 Crear producto y variantes
Como Admin quiero registrar un estilo con sus tallas y colores para poder ingresarlo y venderlo.
- El producto lleva codigo de estilo unico, nombre, genero (dama, caballero, nina, nino), categoria, foto, precio base y precio mayorista.
- Dado un codigo de estilo existente, entonces no se duplica y se ofrece agregarle variantes.
- Cuando crea una variante, entonces nace sin prendas; el QR es de cada prenda, no de la variante.
- Dada una talla y color que ya existen en el producto, entonces no se crea otra variante: se avisa y se ofrece ingresar mercancia a la existente.
- Categoria, talla y color se eligen de listas; no se escriben libres.
- Las tallas se agrupan en adulto y nino, y se ofrecen segun el genero del producto, en su orden (S, M, L; 2, 4, 6), no alfabetico.
- Cuando falta un valor, entonces el Admin lo agrega desde el mismo formulario; en tallas indica ademas el grupo y la posicion.
- Dado un valor que ya existe, aunque cambien mayusculas o espacios al inicio o al final, entonces no se duplica.
- Cuando el Admin retira un valor, entonces deja de ofrecerse y los productos que lo usan lo conservan.

Valores iniciales: tallas de adulto S, M, L, XL, XXL; de nino 2, 4, 6, 8, 10, 12, 16.

Traza: flujo 4; `POST /products`, `POST /products/{id}/variants`; faltan rutas de tallas, colores y categorias (P-01).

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

### US-06 Editar o desactivar producto
Como Admin quiero corregir datos y precios para mantener el catalogo al dia.
- Cuando cambia un precio, entonces las ordenes anteriores conservan el suyo.
- El stock no se puede editar desde esta pantalla.
- Un producto desactivado no se ofrece para nuevas ventas y conserva su historial.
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
- Antes de registrar una prenda suelta sin etiqueta, ve cuantas hay disponibles de esa variante y confirma que no es una de ellas; si lo es, se reimprime su etiqueta (US-09).

Fuera de v1: corregir el costo de un ingreso que ya no se puede anular.

Traza: flujo 4; `POST /inventory/stock-ins`; falta ruta para anular (P-01).

### US-08 Imprimir etiquetas QR
Como Admin quiero imprimir una etiqueta por cada prenda recibida para identificarla y seguirla de forma individual.
- Tras cualquier ingreso se ofrecen las etiquetas de todas las prendas recibidas, cada una con un QR distinto.
- La etiqueta muestra ademas producto, talla, color y un codigo corto legible, por si el QR no se puede leer.
- Cuando reimprime la etiqueta de una prenda, entonces conserva el mismo codigo; no se crea otra prenda.
- La vendedora solo puede reimprimir etiquetas de prendas existentes; las de mercancia nueva las imprime el Admin.
- Cada reimpresion registra quien la hizo y cuando.
- Se genera un PDF para hojas adhesivas, imprimible en una impresora normal.
- La etiqueta tiene dos partes con el mismo QR y codigo corto: una queda en la prenda (cambios y devoluciones) y otra se desprende al vender (US-30).
- El QR contiene solo el codigo de la prenda; la etiqueta no muestra precio.
- El codigo corto no usa caracteres que se confunden (0/O, 1/I/L).

Traza: flujo 4; sin endpoint definido (P-01).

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

Traza: flujos 1, 2, 3 y 7; falta endpoint (P-01).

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
- Escanea varias etiquetas desprendidas e indica metodo de pago y descuento de cada una; puede agrupar las de una misma clienta en una orden.
- Ve el total por metodo de pago antes de confirmar, para compararlo con la caja.
- Dada una prenda que ya no esta disponible, entonces se aparta y las demas ventas se registran.
- La venta apartada queda en una lista de pendientes con prenda, precio, metodo de pago y motivo ("Separada por Ana"); no se pierde al cerrar la app y se puede reintentar cuando se resuelva.

Traza: variante del flujo 1; sin endpoint definido.

### US-11 Crear separado o contraentrega
Como vendedora quiero reservar prendas para una clienta para que nadie mas las venda mientras paga.
- Agrega prendas igual que en US-10; se reserva la prenda exacta que se escanea, no una unidad cualquiera de la variante.
- Cuando confirma, entonces las prendas pasan de disponible a separada y la orden queda InProgress.
- Dada una prenda que ya no esta disponible, entonces no se crea la orden y se indica cual.
- Exige nombre y al menos un medio de contacto (telefono o perfil).
- El abono inicial es opcional, no supera el total y es 0 en contraentrega; se puede dividir entre metodos de pago.
- Dado un registro que se reintenta, entonces no se crea otra orden: se muestra la ya registrada.
- Un separado no vence solo: se anula a mano (US-15) y la lista de ordenes avisa los que llevan mas tiempo sin abonos (US-14).

Traza: flujo 2; `POST /orders` (LayawayOrCod).

### US-12 Registrar abono
Como vendedora quiero registrar pagos parciales para que el saldo este siempre al dia.
- Dado un monto mayor que 0 y hasta el saldo, entonces se registra con metodo, fecha y quien cobro.
- Dado un monto mayor que el saldo, o menor o igual a 0, entonces se rechaza.
- Cuando el saldo llega a 0, entonces la orden queda pagada, pero sigue InProgress hasta la entrega.
- Una vendedora no puede abonar a ordenes ajenas (404); el Admin si.
- Acepta abonos toda orden con saldo, incluida la compra a credito de una revendedora ya Completed; una orden Voided no.
- Dado un abono que se reintenta, entonces no se registra dos veces: se muestra el ya registrado.
- Antes de confirmar ve el monto y el saldo que quedaria.
- Dado un abono mal digitado, entonces solo el Admin lo corrige: se agrega un pago contrario con motivo, sin editar el original, y se registra el correcto.
- La correccion queda marcada como tal y enlazada al abono original; no cuenta como reembolso, porque no sale dinero de la caja.
- Dada una orden ya entregada, cuando la correccion le deja saldo, entonces sigue Completed con saldo pendiente y la app lo advierte al Admin antes de confirmar.

Traza: flujo 2; `POST /orders/{id}/payments`; falta ruta para corregir (P-01).

### US-32 Adjuntar comprobante de pago
Como vendedora quiero guardar la foto del comprobante junto al pago para aclarar dudas sin buscar en chats.
- La foto es opcional en todo pago o devolucion de dinero; la app la sugiere cuando el metodo no es efectivo.
- El pago se guarda primero y la foto despues; dada una foto que falla, entonces el pago no se pierde y la foto se puede reintentar o adjuntar mas tarde.
- La app reduce la foto antes de enviarla; solo se aceptan imagenes y con un tamano maximo.
- La ven quienes pueden ver el pago: el Admin, la vendedora a cargo y la revendedora compradora; el enlace es temporal y nunca publico.
- Dada una foto equivocada, entonces solo el Admin la reemplaza y queda quien y cuando.
- El comprobante es un apoyo: no demuestra que el dinero llego a la cuenta.
- Depuracion: la foto se borra pasado un plazo desde que la orden queda cerrada, sin saldo ni devolucion pendiente; el plazo inicial es de 24 meses y el Admin lo configura (US-28). El pago nunca se borra y muestra "comprobante depurado" con la fecha.

Traza: sin endpoint definido (P-01).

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

Traza: flujo 2; `POST /orders/{id}/deliveries`.

### US-14 Consultar ordenes y saldos
Como usuario quiero ver mis ordenes y lo que falta por cobrar para hacer seguimiento.
- Filtra por estado, tipo y fechas; Admin y vendedora buscan por numero corto o por nombre, telefono o perfil de la clienta, siempre dentro de las ordenes que pueden ver.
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

Traza: sin endpoint definido (P-01).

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
- Dada una devolucion pendiente, entonces aparece en la bandeja con los dias que lleva esperando.
- Dada una confirmacion que se reintenta, entonces no se registra otra devolucion.
- Cuando rechaza, entonces indica el motivo y la orden no cambia.
- Una solicitud ya resuelta no se puede resolver de nuevo.

Traza: flujo 6; `GET /void-requests`, `POST /void-requests/{id}/approve`, `.../reject`; faltan rutas para confirmar el dinero devuelto y la prenda recibida (P-01).

### US-18 Retirar una solicitud
Como vendedora quiero retirar una solicitud que ya no aplica para no hacer perder tiempo al Admin.
- La retira quien tiene la orden a cargo y solo si esta Pending; el Admin no la retira, la rechaza (US-17).
- Cuando la retira, entonces la orden vuelve a aceptar abonos y entrega, y se puede crear otra solicitud.
- Dada una solicitud ya aprobada, entonces no se puede retirar.
- Dados un retiro y una aprobacion al mismo tiempo, entonces solo vale el primero y la otra persona recibe el aviso con el estado actual.

Traza: `POST /void-requests/{id}/cancel`.

### US-19 Registrar cambio de talla
Como vendedora quiero cambiar una prenda por otra para resolverle a la clienta sin anular la venta.
- Escanea la prenda devuelta, que debe estar vendida, y la prenda nueva, que debe estar disponible.
- Dada una prenda dentro del plazo, con etiqueta y sin uso, entonces se permite el cambio; si no, se rechaza con el motivo.
- El plazo cuenta desde el dia en que la clienta se llevo la prenda (venta directa o entrega) y el Admin lo configura (US-28); la orden guarda su fecha limite en ese momento y un cambio posterior del plazo no la altera.
- Cuando confirma, entonces se crea una orden Exchange ligada a la original, la devuelta entra a revision y la nueva queda vendida.
- Si es el mismo producto en otra talla o color, entonces conserva el precio que pago y no hay diferencia.
- Si es otro producto, se compara lo que pago con el precio del nuevo: si cuesta mas, se cobra la diferencia al confirmar.
- Si cuesta menos, la clienta se lleva la prenda de una vez y la diferencia queda como devolucion pendiente: la aprueba el Admin y se cierra al confirmar que el dinero se entrego (US-17).
- Registra el cambio quien tiene la orden a cargo o el Admin.

Traza: flujo 3; `POST /orders/{id}/exchanges`.

### US-20 Revisar prenda devuelta
Como vendedora o Admin quiero revisar las prendas devueltas para volver a vender solo las que estan bien.
- Ve la lista de prendas en revision, con la orden de la que vienen y los dias que llevan.
- Escanea la prenda y la aprueba; entonces pasa a disponible con un movimiento ReviewApproval.
- Al aprobar puede escribir una nota con un detalle pequeno ("hilo suelto en la tira"); la ve quien escanee la prenda antes de venderla.
- Al aprobar se ofrece reimprimir la etiqueta, con el mismo codigo, porque la parte desprendible ya se uso.
- Dada una prenda danada, entonces no se aprueba: sigue en revision hasta que el Admin la de de baja (US-24).

Traza: flujo 3; `POST /inventory/review-approvals`; falta consulta de prendas en revision (P-01).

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

Traza: flujo 7; `POST /orders` (ResellerSale); falta consulta de revendedoras, con su deuda total, para la vendedora (P-01).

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

Traza: flujo 3; `POST /inventory/damage-losses`; falta recibir la prenda de reemplazo (P-01).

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

Traza: `GET /reports/my-earnings`, por renombrar.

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
Por responder. P-01 va antes de los wireframes; P-08, P-09 y P-10 pueden esperar.

| ID | Pregunta | Afecta |
|---|---|---|
| P-01 | Faltan rutas en 05-endpoints: prenda por QR, prendas en revision, revendedoras visibles para la vendedora, listas de tallas, colores y categorias, anulacion de ingreso, correccion de abono, reasignacion de ordenes, confirmacion de dinero devuelto y de prenda recibida, y definir como se suben fotos (productos y comprobantes) y se generan etiquetas, y reemplazo de una prenda separada que se dana. ¿Se agregan? Recomendado: si. | US-04, 07, 08, 09, 12, 17, 20, 21, 24, 31, 32 |
| P-10 | Si una prenda ya cambiada se quiere cambiar otra vez, ¿el plazo empieza de nuevo? Recomendado: no, conserva la fecha limite de la compra original. | US-19 |
| P-08 | ¿Como recupera su clave el Admin root? | US-29 |
| P-09 | ¿Quien puede crear otros Admin y restablecer la clave del root? Recomendado: solo el root crea Admin y nadie mas restablece su clave. | US-03 |

## Diagramas por alinear
Las historias siguen la decision del README; estos diagramas aun muestran otra regla:
| Diagrama | Dice | Decision vigente |
|---|---|---|
| Flujo 2 y estado 1 | Con saldo 0 la orden se completa sola | La entrega es un comando explicito |
| Flujo 7 | ResellerSale a credito nace InProgress | Nace Completed con saldo > 0 |
| Flujo 3 | La revision fisica es solo del Admin | Admin y vendedora aprueban; la baja es solo del Admin |
| ERD | `users` sin marca de cambio de clave ni de root | Agregar `is_password_change_required` e `is_root` |
| ERD | `products` sin genero | Agregar `gender: smallint` |
| ERD | `product_variants` permite repetir talla y color | Agregar indice unico sobre `product_id`, `size_id`, `color_id` |
| ERD | Categoria, talla y color como texto | Tablas `categories` (`name`, `sort_order`, `is_active`), `sizes` (`name`, `size_group`, `sort_order`, `is_active`) y `colors` (`name`, `is_active`); FK `products.category_id`, `product_variants.size_id` y `product_variants.color_id`; nombre unico sin distinguir mayusculas (en tallas, por grupo) |
| ERD | Los movimientos de un mismo ingreso no quedan agrupados | Identificar el ingreso (cabecera con usuario, fecha y anulacion) para poder anularlo completo |
| Estandares | `MovementType` sin anulacion de ingreso ni inventario inicial | Agregar `StockInVoid` e `InitialStock` |
| ERD y secuencia 1 | `orders` sin identificador de intento | Guardar el identificador que envia la app, con indice unico |
| ERD | `payments` no distingue correccion de reembolso ni guarda el intento | Agregar tipo de pago, motivo, FK al pago corregido e identificador que envia la app, con indice unico |
| ERD | `orders` no guarda la entrega ni la verificacion al despachar | Agregar fecha y usuario de entrega, y fecha de verificacion de cada prenda en `order_items` |
| Endpoints | La entrega no recibe prendas ni pago | `POST /orders/{id}/deliveries` recibe los codigos verificados y, opcional, el cobro del saldo; definir como se registra la verificacion al despachar |
| ERD, estandares y endpoints | La orden es de quien la registro (`user_id`) | Agregar `assigned_user_id` (quien la atiende, FK a `users`; nace igual a `user_id`) y quien la tenia a cargo al completarse y filtrar "Propias" de la vendedora por esa columna; guardar el historial de reasignaciones |
| Endpoints | `GET /orders` solo filtra por estado, tipo y fechas | Agregar busqueda por clienta, filtros de saldo, entrega y vendedora, paginacion y totales |
| ERD, flujos y estandares | `seller_markup` es ganancia de la vendedora y el ingreso es `business_unit_price` | Quitar `seller_markup`; guardar `list_unit_price` (precio de lista al vender) y `unit_price` (precio cobrado). Ingreso = suma de `unit_price` |
| Endpoints | `GET /reports/my-earnings` suma `seller_markup` | Renombrar a `GET /reports/my-sales`; agregar a `GET /reports/sales` ventas por vendedora, filtros, devoluciones por su fecha y linea de bajas y perdidas |
| Flujos 5 y 6, estados 1 y 3, ERD y endpoints | Se puede retener el abono, y aprobar la solicitud registra el reembolso y anula la orden | No se retienen abonos. `Approved` autoriza y un estado nuevo, `Refunded`, cierra al confirmar el dinero; guardar quien y cuando lo entrego. `POST /orders/{id}/voids` solo sin abonos |
| Flujo 6 y endpoints | "Notificar a Admin", sin decir como | Contador en la app, sin push; la API entrega los dos conteos (US-17) |
| Estado 3, ERD (nota 7) y endpoints | La solicitud la retira solo quien la creo | La retira quien tiene la orden a cargo |
| Flujo 3, estado 3, ERD (nota 6) y endpoints | La diferencia a favor en un cambio se reembolsa sin aprobacion | La aprueba el Admin y se confirma la entrega del dinero; `void_requests` solo sirve para anular, asi que debe cubrir tambien este caso |
| ERD | `payments` no guarda comprobante | Guardar la clave del archivo (no la imagen ni una URL publica), quien y cuando lo subio y fecha de depuracion |
| ERD | `orders` no guarda cuando quedo cerrada | Confirmar si la fecha de cierre (sin saldo ni devolucion pendiente) se calcula o se guarda |
| Estandares | `app_settings` sin plazo de comprobantes | Agregar `receipt_retention_months` (24) |
| ERD, flujo 3, estandares y endpoints | El plazo de cambio se calcula con el valor actual de `exchange_window_days`, desde la venta | La orden guarda su fecha limite de cambio al entregarse la prenda; el cambio se valida contra esa fecha |
| ERD | `app_settings` sin historial de cambios | Guardar quien, cuando, valor anterior y valor nuevo |

### Impacto del seguimiento por prenda
| Documento | Cambio pendiente |
|---|---|
| ERD | Tabla nueva `product_units` (una fila por prenda: variante, codigo QR, estado, costo, nota de detalle opcional); quitar `qr_code` de `product_variants`; `order_items` e `inventory_movements` apuntan a la prenda |
| Estado 2 | El estado pasa a ser de cada prenda: disponible, separada, en revision, vendida, baja, perdida. El stock es el conteo por estado |
| Flujos 1, 2, 3, 4 y 7 | Se escanea o genera cada prenda, no una cantidad por variante |
| Secuencia 1 | La concurrencia se controla sobre la prenda, no sobre el contador |
| Endpoints y estandares | Rutas de prendas; termino Prenda = `ProductUnit`; `GET /inventory/movements` filtra tambien por prenda y tipo, con paginacion y disponibles despues de cada movimiento |
| ERD, flujos 2 y 3, y estado 2 | Una prenda separada se puede marcar como danada, reemplazar por otra igual o pasar a baja; la orden conserva el rastro de la prenda reemplazada (US-24) |
