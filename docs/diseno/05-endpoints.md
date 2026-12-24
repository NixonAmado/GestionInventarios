# Mapa de endpoints por rol

Roles: **A** = Admin, **S** = Seller, **R** = Reseller. `-` = sin acceso (403).
**Propias** = filtro por dueno: S por `user_id`, R por `buyer_user_id`. Si se pide un recurso ajeno se responde **404**, no 403, para no confirmar que existe (IDOR).
Base: `/api`. API unica, sin gateway.

## Criterios
- **Recursos para lo que es estado, sub-recursos o acciones para los comandos de negocio.** Un abono es `POST /orders/{id}/payments` y no `PATCH /orders/{id}`, porque el comando aplica reglas: saldo, estado, movimientos. Un PATCH generico saltaria los metodos de dominio.
- **Mismo endpoint, distinto DTO por rol** para lo que solo cambia en campos visibles (p. ej. el precio). Se evitan endpoints duplicados por rol; el filtrado de campos va en el mapeo, nunca en el cliente.
- La autorizacion se aplica en dos niveles: el **rol** en el endpoint y la **propiedad** del recurso en el caso de uso.

## Auth
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| POST | /auth/login | anon | anon | anon | 401 generico |
| POST | /auth/refresh | anon | anon | anon | Rotacion (secuencia 2) |
| POST | /auth/logout | Si | Si | Si | Revoca el refresh token actual |
| GET | /users/me | Si | Si | Si | Perfil, rol y si debe cambiar la clave |
| PUT | /users/me/password | Si | Si | Si | Cambia la clave propia y quita la marca de cambio pendiente |

## Usuarios
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| GET | /users | Si | - | - | Filtro `?role=` |
| POST | /users | Si | - | - | Crea Seller o Reseller |
| PATCH | /users/{id} | Si | - | - | Datos, rol, `is_active` |
| POST | /users/{id}/password-resets | Si | - | - | Genera clave temporal aleatoria (se devuelve una sola vez), marca cambio obligatorio y revoca sesiones |

## Catalogo
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| GET | /products | Si | Si | Si | DTO por rol: R sin `base_sale_price`. Filtros `?search=&gender=&category=&size=&color=&inStock=` |
| GET | /products/{id} | Si | Si | Si | Incluye variantes y `stock_available` |
| POST | /products | Si | - | - | |
| PATCH | /products/{id} | Si | - | - | Precios base y mayorista |
| POST | /products/{id}/variants | Si | - | - | Talla/color |
| PATCH | /product-variants/{id} | Si | - | - | Datos de la variante; nunca el stock |

## Inventario (cada comando = un movimiento en el ledger)
| Metodo | Ruta | A | S | R | Movimiento |
|---|---|---|---|---|---|
| POST | /inventory/stock-ins | Si | - | - | StockIn (con `unit_cost`). Recibe varias lineas: un movimiento por variante, todo o nada |
| POST | /inventory/adjustments | Si | - | - | ManualAdjustment (motivo) |
| POST | /inventory/damage-losses | Si | - | - | DamageLoss (motivo) |
| POST | /inventory/review-approvals | Si | Si | - | ReviewApproval (in_review → available) |
| GET | /inventory/movements | Si | - | - | Kardex `?variantId=&from=&to=` |

## Ordenes
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| GET | /orders | Todas | Propias | Propias | Filtros `?status=&type=&from=&to=` |
| GET | /orders/{id} | Todas | Propias | Propias | Incluye saldo calculado |
| GET | /orders/by-number/{orderNumber} | Si | Propias | - | Busqueda por #1045 |
| POST | /orders | Si | Si | - | `type`: DirectSale, LayawayOrCod, ResellerSale (`buyerUserId`). Secuencia 1 |
| POST | /orders/{id}/exchanges | Si | Propias | - | Crea orden Exchange; valida `exchange_window_days` |
| POST | /orders/{id}/payments | Si | Propias | - | Abono; `collected_by_user_id` = usuario actual |
| POST | /orders/{id}/deliveries | Si | Propias | - | Entrega: reserved → Sale, Completed. Exige saldo 0 (o credito) |
| POST | /orders/{id}/voids | Si | Propias | - | Anulacion directa de separado reteniendo abono |

## Solicitudes de anulacion
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| POST | /orders/{id}/void-requests | Si (auto-aprueba) | Propias | - | Max 1 Pending por orden |
| GET | /void-requests | Todas | Propias | - | `?status=Pending` |
| POST | /void-requests/{id}/approve | Si | - | - | Payment negativo + CustomerReturn |
| POST | /void-requests/{id}/reject | Si | - | - | Motivo |
| POST | /void-requests/{id}/cancel | Si (si la creo) | Si (si la creo) | - | |

## Reportes y parametros
| Metodo | Ruta | A | S | R | Nota |
|---|---|---|---|---|---|
| GET | /reports/sales | Si | - | - | Ingreso = business_unit_price; costo y margen |
| GET | /reports/my-earnings | - | Si | - | Suma de su `seller_markup` |
| GET | /app-settings | Si | - | - | |
| PUT | /app-settings/{key} | Si | - | - | |
