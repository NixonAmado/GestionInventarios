# Diseno - Gestion de Inventarios (vestidos de bano)

Fase actual: **diseno antes de codificar**. Ultima sesion: 2026-12-16.

## Entregables
| Archivo | Estado |
|---|---|
| [00-estandares.md](00-estandares.md) | Nomenclatura, glosario, enums, parametros, visibilidad por rol |
| [01-erd.drawio](01-erd.drawio) | ERD en formato clase UML (10 tablas) + nota de decisiones 1-11 |
| [02-flujos.drawio](02-flujos.drawio) | 7 flujos: venta directa, separado/abonos, cambio de talla, ingreso, anulacion, devolucion con aprobacion, venta a revendedora |
| [03-estados.drawio](03-estados.drawio) | Diagramas de estado: 1. Orden, 2. Stock de variante (pendiente: void_request) |
| [scripts/gen_flujos.py](scripts/gen_flujos.py) | Obsoleto: genero la version inicial. 02-flujos.drawio ya se edita a mano; NO regenerar (sobrescribe cambios) |

## Decisiones tomadas
- Estandar: BD/codigo/API/mensajes de commit en ingles, snake_case, PK `<entidad>_id`, FK igual a la PK referenciada, prefijos solo en constraints (`pk_`, `fk_`, `uq_`, `ix_`, `ck_`).
- PK UUID v7 (no autoincremental).
- Cambio de talla = nueva orden `Exchange` con `original_order_id`; plazo en `app_settings.exchange_window_days`; diferencia negativa se reembolsa.
- Saldo por cobrar calculado (`agreed_total - SUM(payments.amount)`), sin columna.
- Reembolsos = payment con monto negativo.
- Devolucion de orden Completed: `void_requests` (vendedora solicita, Admin aprueba).
- Costo: `unit_cost` en cada movimiento StockIn; solo Admin.
- Revendedoras: rol `Reseller` con login (solo consulta); compran a `wholesale_price`; orden `ResellerSale` de contado o credito.
- Ingreso del negocio = `business_unit_price`; `seller_markup` opcional es ganancia de la vendedora y nunca suma a ingresos.
- Contacto: separado, contraentrega o credito exigen nombre + (telefono o `customer_contact`); venta directa opcional. `sales_channel` en cada orden.
- `orders.order_number`: numero corto para clientas (#1045), generado por SEQUENCE de BD, `uq_orders_order_number`; se aceptan huecos. (En ERD.)
- Anulacion de separado (hibrida): retener abono = directa; reembolsar = `void_requests` con aprobacion de Admin (toda salida de dinero pasa por Admin). (En flujos 5 y 6.)
- Reseller v1 = solo consulta; pedidos los registra vendedora/Admin. Evolucion futura: estado `Pending` si se habilita que cree pedidos.
- Estado vs saldo: `status` describe la mercancia, el saldo describe el dinero. ResellerSale a credito nace Completed (stock sale de una vez) con saldo > 0.
- Contraentrega = InProgress con stock reservado hasta el pago.
- Transiciones de estado solo via metodos de dominio; Voided es final.
- Errores de codigo: logging estructurado (Serilog) a destino separado de la BD, con correlation id; no tabla de errores en BD.
- `integration_logs` (auditoria de llamadas a APIs externas): solo cuando exista la primera integracion (YAGNI). Generico (`provider`, `external_reference`, `http_status smallint`), payload enmascarado/truncado, retencion definida.
- Stock: `inventory_movements` es la fuente de verdad (ledger); contadores = cache actualizada en la misma transaccion.
- `ManualAdjustment` solo sobre `stock_available` (Admin, motivo): lo reservado solo cambia por el flujo de la orden.
- `DamageLoss` desde available o in_review (Admin, motivo): distinto de ajuste para separar merma real de descuadre.

## Pendientes por decidir
(ninguno)

## Siguientes entregables
1. Diagramas de estado: orden y stock de variante (hechos), void_request.
2. Secuencia: login + refresh token con rotacion; venta con concurrencia optimista.
3. Mapa de endpoints por rol (+ registro en gateway si aplica).
4. Wireframes Flutter.
5. Al iniciar codigo: configurar Serilog + correlation id (middleware) desde el primer endpoint.
6. Al iniciar codigo + CI: hook `commit-msg` con commitlint para forzar la convencion de [.github/commit-message-instructions.md](../../.github/commit-message-instructions.md).
7. Luego codigo: renombrar entidades/DbContext/RegistrarOrdenAsync al estandar y migracion nueva desde cero.
