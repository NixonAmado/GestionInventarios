# Estandares de nomenclatura

## Idioma
- Base de datos, codigo y API: **ingles**.
- UI de la app: **espanol**.
- Terminos de negocio: ver glosario (lenguaje ubicuo). Un concepto = un termino, igual en BD, codigo y API.

## Base de datos (PostgreSQL)
| Elemento | Regla | Ejemplo |
|---|---|---|
| Tablas | snake_case, plural | `product_variants` |
| Columnas | snake_case, sin prefijo de tabla | `name`, `created_at` |
| PK | `<entidad_singular>_id` (nunca solo `id`) | `user_id` |
| FK | mismo nombre que la PK referenciada; rol si hay ambiguedad | `user_id`, `collected_by_user_id` |
| Booleanos | `is_` / `has_` | `is_active` |
| Fechas | sufijo `_at` (timestamptz, UTC) | `created_at`, `revoked_at` |
| Dinero | `numeric(12,2)` | `agreed_total` |
| Enums | `smallint` + enum C# | `status` |
| Constraint PK | `pk_<tabla>` | `pk_orders` |
| Constraint FK | `fk_<tabla>_<tabla_ref>` | `fk_orders_users` |
| Unique (tambien parcial) | `uq_<tabla>_<columnas>` | `uq_users_email` |
| Indice | `ix_<tabla>_<columnas>` | `ix_inventory_movements_created_at` |
| Check | `ck_<tabla>_<regla>` | `ck_product_units_unit_cost_positive` |

Sin mayusculas ni comillas: PostgreSQL pliega identificadores sin comillas a minusculas.

## C# / EF Core
- Clases y propiedades PascalCase: `User.UserId`, `Order.AgreedTotal`.
- Conversion a snake_case automatica con convencion de nombres en el `DbContext` (no mapear columna por columna).
- Nombres de constraints configurados explicitamente en Fluent API.

## API REST
- Rutas en ingles, plural, kebab-case: `/api/product-variants/{id}`.
- JSON en camelCase.

## Glosario de dominio
| Espanol (negocio/UI) | Ingles (codigo/BD) |
|---|---|
| Usuario | User |
| Producto (diseno/estilo) | Product |
| Variante (producto + talla + color) | ProductVariant |
| Prenda (unidad fisica con QR) | ProductUnit |
| Talla | Size |
| Color / estampado | Color |
| Categoria | Category |
| Foto de producto | ProductPhoto |
| Orden | Order |
| Detalle de orden | OrderItem |
| Pago / abono | Payment |
| Movimiento de inventario (kardex) | InventoryMovement |
| Separado | Layaway |
| Contraentrega | CashOnDelivery |
| Venta directa | DirectSale |
| Anulada | Voided |
| Situacion de la prenda (disponible, separada, en revision...) | ProductUnitStatus |
| Stock disponible (conteo de prendas disponibles, no se guarda) | stock_available |
| Ingreso de mercancia | StockIn |
| Reimpresion de etiqueta | LabelReprint |
| Cambio de talla | Exchange |
| Merma / dano | DamageLoss |
| Canal de venta | sales_channel |
| Direccion de la clienta | customer_address |
| Vendedora de planta | Seller |
| Vendedora externa / revendedora | Reseller |
| Precio mayorista | wholesale_price |
| Precio de lista al vender | list_unit_price |
| Precio cobrado | unit_price |
| Vendedora a cargo | assigned_user_id |
| Reasignacion de orden | OrderReassignment |
| Comprobante de pago | receipt |
| Solicitud de anulacion o devolucion de dinero | VoidRequest |
| Diferencia a favor en un cambio | ExchangeDifference |
| Cambio de un parametro | AppSettingChange |
| Devolucion de cliente | CustomerReturn |
| Venta apartada del lote | SetAsideSale |

## Enums
- `UserRole`: Admin=1, Seller=2, Reseller=3
- `OrderType`: DirectSale=1, LayawayOrCod=2, Exchange=3, ResellerSale=4
- `OrderStatus`: InProgress=1, Completed=2, Voided=3
- `PaymentMethod`: Cash=1, Nequi=2, Daviplata=3, BankTransfer=4
- `PaymentType`: Charge=1, Refund=2, Correction=3
- `VoidRequestStatus`: Pending=1, Approved=2, Rejected=3, Cancelled=4, Refunded=5
- `VoidRequestType`: Void=1, ExchangeDifference=2
- `SetAsideSaleStatus`: Pending=1, Registered=2, Closed=3
- `SalesChannel`: FacebookMarketplace=1, WhatsApp=2, Instagram=3, InPerson=4, Other=5
- `SizeGroup`: Adult=1, Kids=2
- `ProductGender`: Women=1, Men=2, Girls=3, Boys=4
- `MovementType`: StockIn=1, Sale=2, Layaway=3, LayawayRelease=4, ExchangeReturn=5, ReviewApproval=6, ManualAdjustment=7, DamageLoss=8, CustomerReturn=9, StockInVoid=10, InitialStock=11
- `ProductUnitStatus`: Available=1, Reserved=2, InReview=3, Sold=4, WrittenOff=5, Lost=6, StockInVoided=7

## Parametros (app_settings)
| setting_key | Ejemplo | Uso |
|---|---|---|
| `exchange_window_days` | 8 | Dias para un cambio de talla, desde que la clienta se lleva la prenda; la orden guarda su fecha limite |
| `receipt_retention_months` | 24 | Meses que se guarda la foto de un comprobante tras cerrar la orden |

## Visibilidad por rol
| Dato | Admin | Seller | Reseller |
|---|---|---|---|
| unit_cost, margen | Si | No | No |
| Ingresos totales del negocio | Si | No | No |
| base_sale_price | Si | Si | No |
| wholesale_price | Si | Si | Si |
| Disponibilidad (stock_available) | Si | Si | Si |
| Extra sobre el precio de lista | Si | Solo el propio | No |
| Ordenes y saldo | Todas | Solo las que tiene a cargo (assigned_user_id) | Solo las propias (buyer_user_id) |

Regla de reportes: ingreso del negocio = SUM(unit_price), todo lo cobrado; la diferencia con `list_unit_price` es informativa.
