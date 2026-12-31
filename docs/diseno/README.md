# Diseno - Gestion de Inventarios (vestidos de bano)

Fase actual: **diseno antes de codificar**. Ultima sesion: 2026-12-30.

**Proxima sesion:** pantallas en Claude Design. Historias, endpoints, estandares y los cuatro diagramas ya coinciden.
Las pantallas del sprint 1 estan completas en el lienzo, y las del sprint 2 (separados, abonos, entrega, correccion de abono, despacho y filtros) estan en la pagina "Separados y entregas"; las del sprint 3 (anulaciones, devoluciones, cambio de talla y prendas en revision) estan en la pagina "Cambios y devoluciones"; las del sprint 4 (usuarios, reasignar ordenes, editar producto, comprobantes, revendedoras, conteo y bajas) estan en la pagina "Equipo e inventario". las del sprint 5 (ventas en lote, retirar solicitud, movimientos, ventas y margen, mis ventas y ajustes) estan en la pagina "Lotes, reportes y ajustes". Con esto quedan dibujadas las 33 historias. Aprobados expresamente: sprints 3 y 4 (2026-12-30); falta que el usuario apruebe los sprints 1, 2 y 5. Despues: exportar las imagenes aprobadas al repo y empezar codigo (ver "Siguientes entregables"). Tambien falta probar el desenfoque en un celular economico.

## Entregables
| Archivo | Estado |
|---|---|
| [00-estandares.md](00-estandares.md) | Nomenclatura, glosario, enums, parametros, visibilidad por rol |
| [01-erd.drawio](01-erd.drawio) | ERD en formato clase UML (21 tablas) + nota de decisiones 1-32; al dia con el backlog |
| [02-flujos.drawio](02-flujos.drawio) | 7 flujos: venta directa, separado/abonos/entrega, cambio de talla y revision, ingreso y su anulacion, anulacion, devolucion de dinero, venta a revendedora; al dia con el backlog |
| [03-estados.drawio](03-estados.drawio) | Diagramas de estado: 1. Orden, 2. Prenda, 3. Void request; al dia con el backlog |
| [05-endpoints.md](05-endpoints.md) | Mapa de endpoints por rol |
| [04-secuencias.drawio](04-secuencias.drawio) | Secuencias: 1. Venta directa con concurrencia optimista e idempotencia, 2. Login + refresh token con rotacion |
| [06-historias-usuario.md](06-historias-usuario.md) | Product backlog: 33 historias aceptadas, con criterios de aceptacion, prioridad y sprint |
| [Pantallas](https://claude.ai/artifact/TsQ3b3GfyHBaupyePXy6yY) | Claude Design, acceso privado. Venta rapida: escanear, carrito, cobro, venta registrada y prenda no disponible, mas entrada y catalogo; en modo noche y modo dia. Estilo aprobado. Producto, fotos, ingreso, etiquetas, compartir catalogo, perfil, filtros y avisos: en revision. Separar, abono inicial, ordenes, detalle de orden, abonar, corregir abono, despachar, entregar, filtros de ordenes y sus avisos: en revision. Anular, cambiar prenda, pedir y aprobar devoluciones, recibir, entregar dinero y revisar prendas: aprobadas. Usuarios, clave temporal, reasignar, editar producto, comprobantes, venta a revendedora, mis compras, conteo y dar de baja: aprobadas. Ventas en lote, retirar solicitud, movimientos, reportes y ajustes: en revision |
| [scripts/gen_flujos.py](scripts/gen_flujos.py) | Obsoleto: genero la version inicial. 02-flujos.drawio ya se edita a mano; NO regenerar (sobrescribe cambios) |

## Decisiones tomadas
- Estandar: BD/codigo/API/mensajes de commit en ingles, snake_case, PK `<entidad>_id`, FK igual a la PK referenciada, prefijos solo en constraints (`pk_`, `fk_`, `uq_`, `ix_`, `ck_`).
- PK UUID v7 (no autoincremental).
- Cambio de talla = nueva orden `Exchange` con `original_order_id`; plazo en `app_settings.exchange_window_days`, contado desde que la clienta se lleva la prenda. La orden guarda su fecha limite al entregarse, asi que cambiar el plazo no altera lo ya prometido (2026-12-27). Mismo producto conserva el precio pagado; la diferencia a favor de la clienta la aprueba el Admin, sin excepcion a la regla de que toda salida de dinero pasa por el (2026-12-26).
- Saldo por cobrar calculado (`agreed_total - SUM(payments.amount)`), sin columna.
- Reembolsos = payment con monto negativo.
- Devolucion de orden Completed: `void_requests` (vendedora solicita, Admin aprueba).
- Seguimiento por prenda (Must del MVP, 2026-12-22): cada prenda fisica tiene su propio QR y estado. Reemplaza el QR por variante y los contadores de stock como modelo base; ya en todos los diagramas.
- Listas parametrizables (2026-12-23): tallas, colores y categorias en una tabla por concepto (`sizes`, `colors`, `categories`), con FK desde producto o variante; el Admin agrega valores como filas. Se descarta una tabla unica de referencias porque la FK no garantizaria el tipo (una talla podria apuntar a un color). (En ERD.)
- Ingreso errado (2026-12-23): se anula completo con movimientos contrarios, solo si todas sus prendas siguen disponibles; el kardex nunca se edita ni se borra.
- Etiquetas (2026-12-23): PDF en hojas adhesivas. La etiqueta fija va siempre pegada en la bolsa de la prenda; la parte desprendible, con el mismo QR, es opcional y solo sirve para ventas en lote (2026-12-30). El QR lleva solo el codigo y no se imprime precio. Termica: evolucion futura.
- Inventario inicial (2026-12-23): lo que ya existe se carga por la pantalla de ingreso con movimiento `InitialStock`, separado de las compras, con costo aproximado (nunca 0, inflaria el margen).
- Prenda de orden ajena al escanear (2026-12-23): la vendedora ve situacion y nombre de la otra vendedora, nada mas (minimo privilegio, filtrado en la API).
- Cobro (2026-12-23): en una venta directa el pago se puede dividir entre metodos y su suma iguala el total; un abono no se divide, cada metodo es un abono aparte (2026-12-29); el reintento es idempotente (identificador unico generado por la app, con indice unico en BD).
- Abono mal digitado (2026-12-26): solo el Admin lo corrige, con un pago contrario enlazado al original y marcado como correccion, no como reembolso. Quien recibe el dinero no puede anular su propio registro (segregacion de funciones).
- Comprobante de pago (2026-12-26): foto opcional en almacenamiento de objetos privado; la BD guarda solo la clave y la API entrega enlaces temporales tras validar permisos. La foto se depura 24 meses despues de cerrada la orden (`app_settings.receipt_retention_months`); el pago nunca se borra. Verificar con el contador el plazo legal de los soportes.
- Subida de fotos (2026-12-27): por la API, que valida permiso, tipo y tamano. Subir directo al almacen ahorra trafico a la API, pero deja fotos sueltas si falla el ultimo paso; se reconsidera con archivos grandes o mucho volumen.
- Separado abandonado (2026-12-23): se anula a mano, con aviso de dias sin abono; no vence solo porque afecta dinero de la clienta y exigiria un proceso programado.
- Etiqueta danada: si el codigo corto se lee, se escribe a mano y se vende normal; si no se lee ni QR ni codigo, no se vende ni se separa hasta reimprimirla (mismo codigo).
- Venta en local: un solo inventario con dos formas de registro. Normal = venta rapida con escaneo (stock exacto al instante). Horas pico = ventas en lote, solo para prendas con parte desprendible (stock con atraso, Should). Se descarta vender sin identificar la prenda porque rompe el seguimiento individual.
- Costo: `unit_cost` en cada prenda (`product_units`); solo Admin. El margen usa el costo real de cada prenda vendida, no un promedio; confirmar con el contador el metodo para impuestos (2026-12-27).
- Reporte de ventas (2026-12-27): la venta cuenta al completarse la orden, este o no cobrada; la devolucion resta en su propia fecha, para no alterar periodos ya revisados; bajas y perdidas van aparte del margen.
- Revendedoras: rol `Reseller` con login (solo consulta); compran a `wholesale_price`; orden `ResellerSale` de contado o credito. Si ya debe, la app avisa el total antes de vender a credito y no bloquea; tope de credito fuera de v1 (2026-12-26).
- Precio e ingreso (2026-12-26): todo lo cobrado es ingreso del negocio. Cada prenda vendida guarda el precio de lista y el de venta; lo vendido por cada vendedora, y su extra sobre la lista, se calcula y es informativo. Reemplaza `seller_markup` y `business_unit_price`. (En ERD.)
- Contacto (2026-12-29): separado, contraentrega o credito exigen nombre; contraentrega exige ademas `customer_address`, opcional en lo demas. El telefono siempre es opcional: hay clientas que solo escriben por redes. Venta directa opcional. Reemplaza el perfil en redes. `sales_channel` en cada orden.
- `orders.order_number`: numero corto para clientas (#1045), generado por SEQUENCE de BD, `uq_orders_order_number`; se aceptan huecos. (En ERD.)
- Anulacion de separado (2026-12-26): el negocio no se queda con abonos de ventas que no se concretan. Sin abonos = directa; con abonos = `void_requests` con aprobacion del Admin, y la orden se cierra solo al confirmar que el dinero se devolvio. La prenda separada se libera al aprobar, para no bloquearla si la clienta no responde. Autorizar y pagar son hechos distintos. Reemplaza la opcion de retener el abono.
- Aviso de solicitudes (2026-12-27): contador en la app, sin push en v1. La push exige un servicio externo y manejar dispositivos y permisos, y no reemplaza al contador; se agrega si las solicitudes se demoran.
- Pendientes (2026-12-30): una sola bandeja, con contador en Ordenes, para lo que espera a alguien. El Admin ve por aprobar, dinero por entregar y prendas en revision; la vendedora, sus solicitudes y las prendas en revision. Una pantalla por cada lista obligaria a recordar revisar tres sitios. Las acciones siguen validandose por rol en la API.
- Entrada al cambio (2026-12-30): al escanear una prenda ya vendida, la venta rapida ofrece cambiarla o ver su orden; la clienta llega con la prenda, no con el numero de orden.
- Cambio sin bolsa (2026-12-30): se permite buscando la orden y eligiendo la prenda; mucha gente bota la bolsa. La orden prueba la compra y el plazo; que sea la misma prenda lo confirma la vendedora a la vista. Al terminar se reimprime la etiqueta, para que ninguna prenda entre a revision sin QR. Igual al recibir una devolucion.
- Venta a revendedora (2026-12-30): se elige arriba del escaner, antes de escanear, porque cambia el precio de todas las prendas; por defecto es clienta con precio normal.
- Ventas apartadas en el servidor (2026-12-30): `set_aside_sales` y `set_aside_sale_items`. Es dinero ya cobrado: en el celular se perderia con el y el Admin no lo veria. No es una orden con otro estado porque reservaria una prenda que ya tiene otra persona y ensuciaria reportes y saldos. (En ERD.)
- Cerrar una venta apartada (2026-12-30): se permite con motivo y queda quien la cerro. Sin esa salida, una venta que nunca se podra registrar quedaria en Pendientes para siempre.
- Permiso para ver "Mis ventas" (2026-12-30): por vendedora, en `users.has_own_sales_access`, encendido por defecto. Un solo permiso puntual en vez de una tabla de permisos: es el unico caso real; si aparecen mas, se reevalua. (En ERD.)
- Foto del comprobante (2026-12-30): se ofrece despues de guardar el pago y no dentro del formulario; asi una foto que no sube nunca bloquea un cobro.
- Reseller v1 = solo consulta; pedidos los registra vendedora/Admin. Evolucion futura: estado `Pending` si se habilita que cree pedidos.
- Estado vs saldo: `status` describe la mercancia, el saldo describe el dinero. ResellerSale a credito nace Completed (stock sale de una vez) con saldo > 0.
- Contraentrega = InProgress con stock reservado hasta el pago.
- Transiciones de estado solo via metodos de dominio; Voided es final.
- Errores de codigo: logging estructurado (Serilog) a destino separado de la BD, con correlation id; no tabla de errores en BD.
- `integration_logs` (auditoria de llamadas a APIs externas): solo cuando exista la primera integracion (YAGNI). Generico (`provider`, `external_reference`, `http_status smallint`), payload enmascarado/truncado, retencion definida.
- Stock (2026-12-28): conteo de prendas por estado, sin contadores guardados: un contador puede descuadrarse del conteo real. `inventory_movements` guarda un movimiento por prenda con estado anterior y nuevo, en la misma transaccion que cambia `product_units.status`. Indice por variante y estado para que el conteo sea rapido.
- Concurrencia: optimista con `xmin` de PostgreSQL como token (sin columna propia) en `product_units` y `orders` (en ERD). Conflicto → 409 con la situacion actual de la prenda, sin reintento automatico: si cambio, casi siempre ya se vendio (2026-12-28).
- Idempotencia (2026-12-28): se busca la clave antes de guardar y, ademas, un indice unico cubre dos toques simultaneos. Antes de responder un 409 se busca otra vez, para devolver la orden del primer toque y no un error.
- Entrega = completar (2026-12-28): `completed_at` y `completed_by_user_id` guardan fecha y usuario de la entrega; dos fechas para el mismo hecho podrian contradecirse.
- Prenda reemplazada (2026-12-28): la fila original de `order_items` apunta a la nueva (`replaced_by_order_item_id`), igual para cambio de talla y para dano.
- Cierre de la orden (2026-12-28): se calcula, no se guarda; un abono corregido despues la reabriria y una columna quedaria vieja.
- Devoluciones de dinero (2026-12-28): `void_requests` lleva un tipo (`Void` o `ExchangeDifference`) para usar una sola bandeja y una sola aprobacion. El pago negativo apunta a la solicitud y dice quien, cuando y como se entrego; no se repite en la solicitud.
- Diferencia a favor en un cambio (2026-12-28): la solicitud solo se aprueba; no se rechaza ni se retira, porque la clienta ya entrego su prenda y se quedaria sin su dinero.
- Una solicitud abierta por orden (2026-12-28): indice unico parcial sobre Pending y Approved, para que tampoco se cree otra mientras falta entregar el dinero.
- Historial de parametros (2026-12-28): `app_setting_changes`; el ultimo cambio se lee de ahi y no se copia en `app_settings`.
- Ingreso anulado (2026-12-28): sus prendas quedan en un estado propio, `StockInVoided`, y no como baja, para no contar como perdida un error de digitacion.
- Fotos de producto (2026-12-29): un producto tiene varias, en `product_photos`, con orden y color opcional; la primera es la principal. Reemplaza `products.photo_key`. Se guarda la clave del archivo, no una URL, igual que los comprobantes. (En ERD.)
- Proporcion de las fotos (2026-12-29): 3:4 vertical, la que ya usan casi todas las camaras de celular. La prenda va dentro de un marco central (80% del ancho y 78% del alto); el borde es margen para recortar sin danar la prenda.
- Fotos de productos agotados (2026-12-29): se conservan, porque la prenda puede volver a ingresar o ser devuelta. No hay borrado automatico: reducidas pesan poco y un proceso de limpieza costaria mas que el espacio. El Admin quita las que no necesite.
- Compartir catalogo (2026-12-29): la app une en una imagen los estilos disponibles segun los filtros (US-33). Se arma en el celular con el stock del momento y no se guarda. Reemplaza la idea de una foto de grupo con estilos marcados a mano, que envejece con cada venta y pedia una relacion muchos a muchos.
- Auth: access JWT 15 min + refresh 30 dias con rotacion; en BD solo `token_hash`; reuso de token revocado revoca todos los del usuario; mismo 401 para email inexistente y clave mala.
- Desactivar usuario: efecto inmediato. La API valida `is_active` en cada peticion autenticada (no espera a que venza el access token) y al desactivar se revocan sus refresh tokens. Costo: una lectura por PK por peticion.
- Clave temporal: aleatoria, generada con un generador criptografico, visible una sola vez y guardada solo como hash. Al crear un usuario o cuando el Admin restablece su clave, queda `users.is_password_change_required = true`; la API bloquea lo demas hasta que la cambie (no basta el panel en la app).
- Admin root: `users.is_root`, creado con datos semilla; no se puede desactivar ni cambiar de rol. Es una marca, no un rol nuevo: tiene los permisos de Admin y, ademas, es el unico que gestiona cuentas Admin (2026-12-28).
- Recuperar la clave del root (2026-12-28): comando de mantenimiento en el servidor, no un endpoint: quien lo ejecuta ya demostro acceso al servidor. Genera el hash con el mismo codigo del login; editar la tabla a mano es propenso a errores y deja las sesiones abiertas.
- Cambio sobre cambio (2026-12-28): la orden Exchange guarda su propia fecha limite al completarse, asi que el plazo empieza de nuevo sin regla especial.
- ReviewApproval (in_review → available): Admin y Seller. Una prenda con un detalle pequeno se aprueba con una nota visible al escanearla; no hay estado "con detalle" (2026-12-26).
- Entrega de separado/contraentrega: comando explicito (`POST /orders/{id}/deliveries`); pagado y entregado son hechos distintos. Se verifica cada prenda por su codigo, se puede cobrar el saldo en la misma transaccion y la orden se entrega completa; entregas parciales fuera de v1 (YAGNI) (2026-12-26).
- Recurso ajeno → 404 (no 403) para no revelar que existe.
- `ManualAdjustment` solo sobre prendas disponibles o perdidas que aparecen (Admin, motivo; conteo por variante, 2026-12-26): lo reservado solo cambia por el flujo de la orden.
- `DamageLoss` desde disponible, en revision o separada (Admin, motivo): distinto de ajuste para separar merma real de descuadre. Si la prenda estaba separada, se reemplaza por otra igual en la misma transaccion y la orden conserva precio y abonos; sin otra igual, queda marcada como danada y bloquea la entrega (2026-12-27).
- Visibilidad: Admin ve todas las ordenes; Seller solo las que tiene a cargo (`assigned_user_id`); Reseller solo las propias (`buyer_user_id`).
- Reasignacion de ordenes (2026-12-26): a criterio del Admin. Quien registro (`user_id`) y quien atiende (`assigned_user_id`) son datos distintos; la venta cuenta para quien la tiene a cargo al completarse (`sold_by_user_id`). (En ERD.)
- `void_requests`: estado `Cancelled` (la retira quien tiene la orden a cargo, `cancelled_at`); tras Rejected/Cancelled se permite nueva solicitud; Admin que solicita se auto-aprueba con traza.
- Cobro cruzado (MVP): solo la vendedora duena de la orden o el Admin registran abonos; `collected_by_user_id` se mantiene (el Admin cobra ordenes ajenas). Evolucion futura: visibilidad por punto de venta (`store_id`) en vez de por vendedora.
- Pantallas en Claude Design (2026-12-28), en vez de wireframes en drawio: se revisa sobre pantallas casi reales. El diseno vive fuera del repo; al aprobar cada pantalla se exporta una imagen al repo para conservar el historial.
- App reutilizable (2026-12-28): la marca es configuracion, no codigo. Se configuran nombre, logo, color principal, color de acento, letra de titulos y esquinas. Son iguales para todas las marcas los colores de aviso (listo, atencion, error), el lugar de los botones y los tamanos minimos (letra base 16 px, boton 44 px). El texto sobre el color de marca pasa a blanco o negro segun contraste. En Flutter, ninguna pantalla escribe un color o nombre de marca directo: lo toma del tema.
- Un negocio, una app (P-12, 2026-12-28): cada negocio tiene su propia instalacion y su base de datos; ninguna tabla separa por negocio y el ERD no cambia. La marca se define en un archivo de configuracion por negocio, al generar su app (el nombre y el icono del celular se fijan en ese momento), no en `app_settings`. Se descarta una sola instalacion compartida: cada consulta tendria que filtrar por negocio y un olvido mostraria datos ajenos.
- Estilo visual (2026-12-28): cristal esmerilado sobre aurora. Tarjetas translucidas con desenfoque de 16 a 24 px, borde de 1 px y esquinas de 16 a 20 px; iconos sobre cuadros de color solido. Sin texturas de fondo ni dibujos de prendas. Contraste minimo 4.5:1 en texto normal. En Flutter el desenfoque real va solo en barras y paneles fijos; las filas de listas usan color translucido, por rendimiento. Falta probarlo en un celular economico.
- Insignias de rol (2026-12-29): Admin y Admin root se distinguen con texto e icono, no solo con color, para que cualquiera las reconozca. Solo informan: el permiso lo valida siempre la API.
- Modo noche y modo dia (2026-12-28): mismas pantallas, solo cambian los colores del tema. La app sigue al celular hasta que la persona elige en su perfil (Automatico, Dia o Noche) o con el boton de la entrada; la eleccion se guarda en ese celular, no en la base de datos.

| Color del tema | Noche | Dia |
|---|---|---|
| Fondo | `#0B0F19` | `#E9EDFB` |
| Texto principal | `#FFFFFF` | `#0B0F19` |
| Texto secundario | blanco al 70% | `#0B0F19` al 72% |
| Cristal | blanco al 8-15% | blanco al 50-90% |

## Pendientes por decidir
Ninguno por ahora.

## Siguientes entregables
1. ~~Diagramas de estado~~ (hecho).
2. ~~Secuencias: venta y login + refresh~~ (hecho).
3. ~~Mapa de endpoints por rol~~ (hecho; API unica, sin gateway).
4. ~~Historias de usuario~~ (hecho; sin preguntas abiertas).
5. Pantallas en Claude Design, a partir de las pantallas del backlog (en curso).
6. Al iniciar codigo: configurar Serilog + correlation id (middleware) desde el primer endpoint.
7. Al iniciar codigo + CI: hook `commit-msg` con commitlint para forzar la convencion de [.github/commit-message-instructions.md](../../.github/commit-message-instructions.md).
8. Luego codigo: renombrar entidades/DbContext/RegistrarOrdenAsync al estandar y migracion nueva desde cero.
