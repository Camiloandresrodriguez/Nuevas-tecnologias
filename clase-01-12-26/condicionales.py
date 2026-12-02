#empresa_nombre = "DataTech_solutions"
#fecha_reporte = "2026-08-10"
#transacciones_usd = [1500, 2300, 1800, 2700, 3200]

#reporte_financciero = {}
#reporte_financciero["empresa_nombre"] = "DataTech_solutions"
#reporte_financciero["fecha_reporte"] = "2026-08-10"
#reporte_financciero["transacciones_usd"] = [1500, 2300, 1800, 2700, 3200]
#print(reporte_financciero)

#reporte_financiero = {
    
#    "empresa_nombre": empresa_nombre,
#    "fecha_reporte": fecha_reporte,
#    "transacciones_usd": transacciones_usd
#}

#print(reporte_financiero)

#---------------------------------------------------------------

#gestor de caja simple, pedir valor de un producto, pedir la cantidad de unidades, imprimir el valor del subtota, aplicar el Iva = 19% e imprimir el total de la factura

valor_producto = float(input("Ingrese el valor del producto: "))
cantidad_unidades = int(input("Ingrese la cantidad de unidades: "))
subtotal = valor_producto * cantidad_unidades
iva = subtotal * 0.19
total = subtotal + iva
print(f"Subtotal: ${subtotal:.2f}")
print(f"IVA (19%): ${iva:.2f}")
print(f"Total: ${total:.2f}")          