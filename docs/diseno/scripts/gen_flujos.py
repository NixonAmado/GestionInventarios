import sys
from xml.sax.saxutils import quoteattr

ST = {
    't': 'ellipse;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#666666;',
    'p': 'rounded=1;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;',
    'd': 'rhombus;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;',
    'x': 'shape=process;whiteSpace=wrap;html=1;backgroundOutline=1;fillColor=#d5e8d4;strokeColor=#82b366;align=left;spacingLeft=14;',
    'e': 'ellipse;whiteSpace=wrap;html=1;fillColor=#f8cecc;strokeColor=#b85450;',
}
SZ = {'t': (200, 50), 'p': (220, 60), 'd': (200, 90), 'x': (260, 110), 'e': (200, 60)}
CW, RH = 320, 140

FLOWS = [
 ('1. Venta directa', [
  ('s', 't', 'Inicio: escanear QR o buscar prenda', 0, 0),
  ('a', 'p', 'Consultar variante (stock, precio base)', 0, 1),
  ('d1', 'd', 'stock_available &gt;= cantidad?', 0, 2),
  ('n1', 'e', 'Informar sin stock', 1, 2),
  ('b', 'p', 'Agregar al carrito: business_unit_price (descuento) + seller_markup opcional', 0, 3),
  ('d2', 'd', 'Mas prendas?', 0, 4),
  ('c', 'p', 'sales_channel + cliente/contacto (opcional) + metodo de pago', 0, 5),
  ('tx', 'x', '<b>Transaccion</b><br>stock_available -= n<br>order DirectSale / Completed<br>order_items + movement Sale<br>payment', 0, 6),
  ('d3', 'd', 'Conflicto de concurrencia (xmin)?', 0, 7),
  ('r', 'p', 'Rollback, recargar stock y avisar', 1, 7),
  ('f', 't', 'Venta registrada', 0, 8),
 ], [('s','a',''),('a','d1',''),('d1','n1','No'),('d1','b','Si'),('b','d2',''),('d2','s','Si'),
     ('d2','c','No'),('c','tx',''),('tx','d3',''),('d3','r','Si'),('r','a',''),('d3','f','No')]),

 ('2. Separado y abonos', [
  ('s', 't', 'Inicio: seleccionar prendas', 0, 0),
  ('d1', 'd', 'stock_available suficiente?', 0, 1),
  ('n1', 'e', 'Sin stock', 1, 1),
  ('a', 'p', 'Cliente: nombre + telefono o contacto (perfil FB / IG) + sales_channel', 0, 2),
  ('b', 'p', 'Total acordado + abono inicial (0 si contraentrega)', 0, 3),
  ('tx', 'x', '<b>Transaccion</b><br>stock_available -&gt; stock_reserved<br>order LayawayOrCod / InProgress<br>movement Layaway<br>payment si abono &gt; 0', 0, 4),
  ('f1', 't', 'Separado activo', 0, 5),
  ('s2', 't', 'Inicio: registrar abono / pago contraentrega', 2, 0),
  ('d2', 'd', '0 &lt; monto &lt;= saldo?', 2, 1),
  ('n2', 'e', 'Rechazar monto', 3, 1),
  ('tx2', 'x', '<b>Transaccion</b><br>payment (collected_by_user_id)', 2, 2),
  ('d3', 'd', 'saldo = 0?', 2, 3),
  ('tx3', 'x', '<b>Transaccion</b><br>stock_reserved -= n<br>movement Sale<br>order Completed', 2, 4),
  ('f2', 't', 'Sigue InProgress', 3, 3),
  ('f3', 't', 'Orden completada', 2, 5),
 ], [('s','d1',''),('d1','n1','No'),('d1','a','Si'),('a','b',''),('b','tx',''),('tx','f1',''),
     ('s2','d2',''),('d2','n2','No'),('d2','tx2','Si'),('tx2','d3',''),('d3','f2','No'),('d3','tx3','Si'),('tx3','f3','')]),

 ('3. Cambio de talla', [
  ('s', 't', 'Inicio: clienta pide cambio', 0, 0),
  ('a', 'p', 'Buscar orden original', 0, 1),
  ('d1', 'd', 'En la orden, dentro de exchange_window_days, con etiqueta y sin uso?', 0, 2),
  ('n1', 'e', 'Rechazar cambio', 1, 2),
  ('b', 'p', 'Escanear nueva prenda / talla', 0, 3),
  ('d2', 'd', 'Nueva con stock_available?', 0, 4),
  ('n2', 'e', 'Ofrecer otra o cancelar', 1, 4),
  ('d3', 'd', 'Diferencia de precio?', 0, 5),
  ('p1', 'p', '&gt; 0: cobrar diferencia (payment +)', 1, 5),
  ('p2', 'p', '&lt; 0: reembolso (payment -)', 1, 6),
  ('tx', 'x', '<b>Transaccion</b><br>order Exchange (original_order_id)<br>devuelta: stock_in_review += 1 (ExchangeReturn)<br>nueva: stock_available -= 1 (Sale)<br>payment si aplica', 0, 7),
  ('f', 't', 'Cambio registrado', 0, 8),
  ('s2', 't', 'Inicio: revision fisica (Admin)', 2, 0),
  ('d4', 'd', 'Prenda en buen estado?', 2, 1),
  ('x1', 'x', 'stock_in_review -&gt; stock_available<br>movement ReviewApproval', 2, 2),
  ('x2', 'x', 'stock_in_review -= 1<br>movement DamageLoss', 3, 2),
 ], [('s','a',''),('a','d1',''),('d1','n1','No'),('d1','b','Si'),('b','d2',''),('d2','n2','No'),('d2','d3','Si'),
     ('d3','p1','Mayor'),('d3','p2','Menor'),('d3','tx','Igual'),('p1','tx',''),('p2','tx',''),('tx','f',''),
     ('s2','d4',''),('d4','x1','Si'),('d4','x2','No')]),

 ('4. Ingreso de mercancia', [
  ('s', 't', 'Inicio (Admin): recibir mercancia', 0, 0),
  ('d1', 'd', 'Estilo existe (style_code)?', 0, 1),
  ('a', 'p', 'Crear product: foto comprimida -&gt; Cloudinary, precio base', 1, 1),
  ('d2', 'd', 'Variante (talla / color) existe?', 0, 2),
  ('b', 'p', 'Crear variante + generar qr_code', 1, 2),
  ('c', 'p', 'Cantidad + unit_cost', 0, 3),
  ('tx', 'x', '<b>Transaccion</b><br>stock_available += n<br>movement StockIn (unit_cost)', 0, 4),
  ('d3', 'd', 'Variante nueva?', 0, 5),
  ('q', 'p', 'Imprimir etiquetas QR (n)', 1, 5),
  ('f', 't', 'Mercancia disponible', 0, 6),
 ], [('s','d1',''),('d1','a','No'),('a','d2',''),('d1','d2','Si'),('d2','b','No'),('b','c',''),('d2','c','Si'),
     ('c','tx',''),('tx','d3',''),('d3','q','Si'),('q','f',''),('d3','f','No')]),

 ('5. Anulacion', [
  ('s', 't', 'Inicio: anular orden InProgress', 0, 0),
  ('a', 'p', 'Ingresar void_reason (obligatorio)', 0, 1),
  ('d1', 'd', 'Tiene abonos?', 0, 2),
  ('d2', 'd', 'Reembolsar o retener?', 1, 2),
  ('p1', 'p', 'payment negativo = total abonado', 1, 3),
  ('p2', 'p', 'Abono queda como ingreso', 2, 3),
  ('tx', 'x', '<b>Transaccion</b><br>stock_reserved -&gt; stock_available<br>movement LayawayRelease<br>status Voided, voided_at, voided_by_user_id', 0, 4),
  ('f', 't', 'Orden anulada', 0, 5),
 ], [('s','a',''),('a','d1',''),('d1','tx','No'),('d1','d2','Si'),('d2','p1','Reembolsar'),('d2','p2','Retener'),
     ('p1','tx',''),('p2','tx',''),('tx','f','')]),

 ('6. Devolucion con aprobacion', [
  ('s', 't', 'Inicio (Vendedora o Admin): devolver orden Completed', 0, 0),
  ('d1', 'd', 'Ya hay void_request Pending?', 0, 1),
  ('n1', 'e', 'Mostrar solicitud existente', 1, 1),
  ('a', 'p', 'reason + refund_amount (&lt;= total pagado)', 0, 2),
  ('x1', 'x', 'void_request status Pending', 0, 3),
  ('f1', 't', 'Notificar a Admin', 0, 4),
  ('s2', 't', 'Inicio (Admin): revisar solicitud', 2, 0),
  ('d2', 'd', 'Aprobar?', 2, 1),
  ('x2', 'x', 'status Rejected<br>reviewed_by, reviewed_at, review_notes', 3, 1),
  ('x3', 'x', '<b>Transaccion</b><br>status Approved<br>payment negativo = refund_amount<br>stock_in_review += n (CustomerReturn)<br>order Voided, voided_at, voided_by', 2, 2),
  ('f2', 't', 'Prenda pasa a revision fisica (flujo 3)', 2, 3),
 ], [('s','d1',''),('d1','n1','Si'),('d1','a','No'),('a','x1',''),('x1','f1',''),
     ('s2','d2',''),('d2','x2','No'),('d2','x3','Si'),('x3','f2','')]),

 ('7. Venta a revendedora', [
  ('s', 't', 'Inicio (Admin / Vendedora): revendedora elige prendas', 0, 0),
  ('a', 'p', 'Seleccionar buyer_user_id (Reseller) + escanear prendas', 0, 1),
  ('d1', 'd', 'stock_available suficiente?', 0, 2),
  ('n1', 'e', 'Sin stock', 1, 2),
  ('b', 'p', 'Precio sugerido = wholesale_price (ajustable); seller_markup = null', 0, 3),
  ('d2', 'd', 'Pago?', 0, 4),
  ('x1', 'x', '<b>Transaccion</b><br>stock_available -= n (Sale)<br>order ResellerSale / Completed<br>payment total', 0, 5),
  ('x2', 'x', '<b>Transaccion</b><br>stock_available -= n (Sale)<br>order ResellerSale / InProgress<br>payment inicial si &gt; 0', 1, 5),
  ('f1', 't', 'Venta cerrada', 0, 6),
  ('f2', 't', 'Abonos con flujo 2 (registrar abono)', 1, 6),
 ], [('s','a',''),('a','d1',''),('d1','n1','No'),('d1','b','Si'),('b','d2',''),('d2','x1','Contado'),('d2','x2','Credito'),
     ('x1','f1',''),('x2','f2','')]),
]

def page(i, name, nodes, edges):
    out = ['<diagram id="f%d" name=%s><mxGraphModel grid="1" gridSize="10" page="1" pageWidth="1400" pageHeight="1400"><root><mxCell id="0"/><mxCell id="1" parent="0"/>' % (i, quoteattr(name))]
    for nid, k, txt, col, row in nodes:
        w, h = SZ[k]
        x = 60 + col * CW + (260 - w) // 2
        y = 40 + row * RH + (110 - h) // 2
        out.append('<mxCell id="%s" value=%s style="%s" vertex="1" parent="1"><mxGeometry x="%d" y="%d" width="%d" height="%d" as="geometry"/></mxCell>'
                   % (nid, quoteattr(txt), ST[k], x, y, w, h))
    for n, (a, b, lbl) in enumerate(edges):
        out.append('<mxCell id="e%d" value=%s style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="%s" target="%s"><mxGeometry relative="1" as="geometry"/></mxCell>'
                   % (n, quoteattr(lbl), a, b))
    out.append('</root></mxGraphModel></diagram>')
    return ''.join(out)

xml = '<mxfile host="app.diagrams.net">' + ''.join(page(i, *f) for i, f in enumerate(FLOWS)) + '</mxfile>'
open(sys.argv[1], 'w', encoding='utf-8').write(xml)
