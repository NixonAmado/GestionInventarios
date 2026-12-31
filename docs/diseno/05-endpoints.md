# Mapa de endpoints por rol

Roles: **A** = Admin, **S** = Seller, **R** = Reseller. `-` = sin acceso (403).
**Propias** = filtro por dueno: S por `assigned_user_id` (quien atiende la orden), R por `buyer_user_id`. Si se pide un recurso ajeno se responde **404**, no 403, para no confirmar que existe (IDOR).
Base: `/api`. API unica, sin gateway.

## Criterios
- **Recursos para lo que es estado, sub-recursos o acciones para los comandos de negocio.** Un abono es `POST /orders/{id}/payments` y no `PATCH /orders/{id}`, porque el comando aplica reglas: saldo, estado, movimientos. Un PATCH generico saltaria los metodos de dominio.
- **Mismo endpoint, distinto DTO por rol** para lo que solo cambia en campos visibles (p. ej. el precio). Se evitan endpoints duplicados por rol; el filtrado de campos va en el mapeo, nunca en el cliente.
- La autorizacion se aplica en dos niveles: el **rol** en el endpoint y la **propiedad** del recurso en el caso de uso.
- **Reintentos seguros:** los comandos que crean ordenes o mueven dinero, y la entrega, reciben el encabezado `Idempotency-Key`, generado por la app en cada intento de registro. Si la clave ya se uso, se responde lo ya registrado.
- **Prenda ocupada → 409** con su situacion actual, para que la app la muestre sin otra consulta.
- **Listas por paginas:** `?page=&pageSize=`, con lo mas reciente primero salvo que se indique otra cosa.
- **Fotos:** suben por la API (`multipart/form-data`), que valida permiso, tipo de imagen y tamano maximo antes de guardarlas en almacenamiento privado. Se leen con enlaces temporales.

## Auth
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| POST | /auth/login | anon | anon | anon | 401 generico |
| POST | /auth/refresh | anon | anon | anon | Rotacion (secuencia 2) |
| POST | /auth/logout | Si | Si | Si | Revoca el refresh token actual |
| GET | /users/me | Si | Si | Si | Perfil, rol, `is_root`, si debe cambiar la clave y si puede ver sus ventas |
| PUT | /users/me/password | Si | Si | Si | Cambia la clave propia y quita la marca de cambio pendiente |

## Usuarios
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| GET | /users | Si | - | - | Filtro `?role=` |
| POST | /users | Si | - | - | Crea Seller o Reseller; Admin solo si lo crea el root (403) |
| PATCH | /users/{id} | Si | - | - | Datos, rol, `is_active`, `has_own_sales_access` (solo Seller). Dar rol Admin o modificar a un Admin: solo el root (403) |
| POST | /users/{id}/password-resets | Si | - | - | Genera clave temporal aleatoria (se devuelve una sola vez), marca cambio obligatorio y revoca sesiones. La de un Admin, solo el root; la del root no se restablece por la API |

## Catalogo
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| GET | /products | Si | Si | Si | DTO por rol: R sin `base_sale_price`. Filtros `?search=&gender=&category=&size=&color=&inStock=`. La foto de cada producto es la primera que sirve para un color que cumple los filtros |
| GET | /products/{id} | Si | Si | Si | Incluye variantes, `stock_available` y fotos en su orden |
| POST | /products | Si | - | - | |
| PATCH | /products/{id} | Si | - | - | Datos, precios base y mayorista, `is_active` |
| POST | /products/{id}/photos | Si | - | - | Sube una foto, con color opcional. 400 si el color no es de una variante del producto |
| PATCH | /product-photos/{id} | Si | - | - | Color y orden |
| DELETE | /product-photos/{id} | Si | - | - | Quita la foto y su archivo |
| POST | /products/{id}/variants | Si | - | - | Talla/color |
| PATCH | /product-variants/{id} | Si | - | - | Datos de la variante; nunca el stock |
| GET | /sizes, /colors, /categories | Si | Si | Si | Valores activos, para formularios y filtros; tallas con grupo y orden |
| POST | /sizes, /colors, /categories | Si | - | - | 409 si el valor ya existe |
| PATCH | /sizes/{id}, /colors/{id}, /categories/{id} | Si | - | - | Nombre, orden, `is_active` (retirar) |

## Prendas y etiquetas
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| GET | /product-units | Si | Si | - | `?variantId=&status=`. Prendas en revision (orden de origen y dias), conteo y busqueda sin etiqueta. S sin costo |
| GET | /product-units/{code} | Si | Si | - | Por QR o codigo corto: prenda, situacion y orden. En orden ajena S recibe solo la situacion y el nombre de la vendedora |
| GET | /inventory/stock-ins/{id}/labels | Si | - | - | PDF con las etiquetas de todo el ingreso. `?includeTearOff=` agrega la parte desprendible (por defecto no) |
| POST | /product-units/{id}/label-reprints | Si | Si | - | PDF de una etiqueta con el mismo codigo, con `includeTearOff` opcional; registra quien y cuando |

## Inventario (cada comando = un movimiento en el ledger)
| Metodo | Ruta | A | S | R | Movimiento |
|---|---|---|---|---|---|
| POST | /inventory/stock-ins | Si | - | - | StockIn o InitialStock (con `unit_cost`). Recibe varias lineas: crea una prenda y un movimiento por unidad, todo o nada |
| POST | /inventory/stock-ins/{id}/voids | Si | - | - | StockInVoid (motivo). 409 si alguna prenda ya no esta disponible |
| POST | /inventory/adjustments | Si | - | - | ManualAdjustment (motivo): marca perdida o recupera una perdida que aparecio |
| POST | /inventory/damage-losses | Si | - | - | DamageLoss (motivo). Si la prenda esta separada, recibe la de reemplazo; sin ella, queda marcada como danada |
| POST | /inventory/review-approvals | Si | Si | - | ReviewApproval (en revision → disponible), con nota opcional |
| GET | /inventory/movements | Si | - | - | Kardex `?variantId=&unitCode=&type=&from=&to=`; por variante incluye las disponibles despues de cada movimiento |

## Ordenes
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| GET | /orders | Todas | Propias | Propias | Filtros `?status=&type=&from=&to=&search=&hasBalance=&readyToDeliver=&sellerId=&sort=` (`sellerId` solo A). Devuelve cantidad y suma de saldos |
| GET | /orders/{id} | Todas | Propias | Propias | Incluye saldo calculado |
| GET | /orders/by-number/{orderNumber} | Si | Propias | - | Busqueda por #1045 |
| POST | /orders | Si | Si | - | `type`: DirectSale, LayawayOrCod, ResellerSale (`buyerUserId`). Secuencia 1. Las ventas en lote usan esta ruta, una peticion por orden: si una falla, las demas quedan y la app guarda esa como venta apartada |
| POST | /orders/reassignments | Si | - | - | Una o varias ordenes a otra vendedora activa o Admin |
| POST | /orders/{id}/exchanges | Si | Propias | - | Crea orden Exchange. La prenda devuelta llega por codigo o, si vino sin bolsa, por su renglon de la orden; valida la fecha limite de cambio guardada en la orden. Si hay diferencia a favor de la clienta, crea la solicitud para el Admin |
| POST | /orders/{id}/payments | Si | Propias | - | Abono; `collected_by_user_id` = usuario actual |
| POST | /payments/{id}/corrections | Si | - | - | Pago contrario enlazado al original, con motivo, y el pago correcto si aplica |
| POST | /payments/{id}/receipt | Si | Propias | - | Adjunta la foto del comprobante. 409 si ya tiene una |
| PUT | /payments/{id}/receipt | Si | - | - | Reemplaza una foto equivocada; registra quien y cuando |
| GET | /payments/{id}/receipt | Si | Propias | Propias | Enlace temporal a la foto |
| POST | /orders/{id}/dispatches | Si | Propias | - | Verifica las prendas al enviarlas a domicilio; siguen separadas |
| POST | /orders/{id}/deliveries | Si | Propias | - | Recibe los codigos verificados y, opcional, el cobro del saldo. Exige saldo 0 al terminar; la orden queda Completed |
| POST | /orders/{id}/item-replacements | Si | - | - | Cambia una prenda marcada como danada por otra igual disponible |
| POST | /orders/{id}/voids | Si | Propias | - | Anulacion directa, solo sin abonos (motivo) |

## Ventas apartadas
Ventas de un lote ya cobradas que no se pudieron registrar porque la prenda no estaba disponible. **Propias** = las que registro cada vendedora (`user_id`).

| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| POST | /set-aside-sales | Si | Si | - | Prendas, precios y metodo de pago. Recibe `Idempotency-Key`; la app reintenta hasta que quede guardada |
| GET | /set-aside-sales | Todas | Propias | - | `?status=`; primero las mas antiguas. Incluye la situacion actual de cada prenda y quien la separo o vendio |
| POST | /set-aside-sales/{id}/register | Si | Propias | - | Crea la venta directa y la marca Registered en la misma transaccion. La orden queda a cargo de quien hizo la venta. 409 si la prenda sigue ocupada o si ya no esta Pending |
| POST | /set-aside-sales/{id}/close | Si | Propias | - | Motivo obligatorio; queda quien y cuando. No crea orden ni pago. 409 si ya no esta Pending |

## Solicitudes de anulacion
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| POST | /orders/{id}/void-requests | Si (auto-aprueba) | Propias | - | Max 1 abierta (Pending o Approved) por orden |
| GET | /void-requests | Todas | Propias | - | `?status=`; primero las mas antiguas, con dias de espera |
| GET | /void-requests/summary | Todas | Propias | - | Conteos para el contador: por aprobar y con dinero por entregar |
| POST | /void-requests/{id}/approve | Si | - | - | Autoriza; libera la prenda separada. No registra el dinero |
| POST | /void-requests/{id}/refunds | Si | Propias | - | Confirma el dinero entregado (metodo y fecha): registra el pago negativo |
| POST | /void-requests/{id}/item-returns | Si | Propias | - | Confirma la prenda recibida, por codigo o por su renglon de la orden: CustomerReturn, pasa a revision |
| POST | /void-requests/{id}/reject | Si | - | - | Motivo. 409 si es una diferencia por cambio: solo se aprueba |
| POST | /void-requests/{id}/cancel | - | Propias | - | Solo Pending; el Admin no la retira, la rechaza. 409 si es una diferencia por cambio |

## Revendedoras
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| GET | /resellers | Si | Si | - | Nombre, si esta activa y deuda total. S no ve las ordenes que la componen |

## Reportes y parametros
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| GET | /reports/sales | Si | - | - | `?from=&to=&sellerId=&categoryId=&type=`. Ingreso, costo real, margen, ventas por vendedora, y bajas y perdidas aparte |
| GET | /reports/my-sales | - | Con permiso | - | `?from=&to=`. 403 si el Admin le quito `has_own_sales_access`; se lee de la BD en cada consulta, no del token. Mismo calculo que el anterior, solo lo suyo y sin costos; incluye las ordenes que lo componen |
| GET | /app-settings | Si | - | - | Valor y ultimo cambio (quien y cuando) |
| PUT | /app-settings/{key} | Si | - | - | Guarda valor anterior y nuevo |
