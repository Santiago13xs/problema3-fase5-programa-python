# Problema 3 - Auditoria de inventario
# Nombre: Santiago Cañola Medina
# Fecha: Mayo 26 2026
# Curso: Fundamentos de programacion

def cuanto_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad

print("=== INGRESO DE INVENTARIO ===")
print("Ingrese el stock actual de cada articulo:")
print()

toner       = int(input("Toner impresora:    "))
resma       = int(input("Resmas de papel carta:  "))
esferos  = int(input("Caja de esferos:    "))
archivador  = int(input("Archivadores:       "))
marcadores  = int(input("Marcadores:         "))

inventario = [
    ["A001", "Toner impresora",     toner,      10],
    ["A002", "Resma de papel carta", resma,      20],
    ["A003", "Caja de esferos",     esferos,  12],
    ["A004", "Archivadores",        archivador,  15],
    ["A005", "Marcadores",          marcadores,  30],
]

print()
print("=== LISTA DE PEDIDOS ===")
print("---------------------------")

for i in range(len(inventario)):
    nombre = inventario[i][1]
    actual = inventario[i][2]
    minimo = inventario[i][3]

    pedido = cuanto_pedir(actual, minimo)

    if pedido > 0:
        print("Articulo:", nombre, "- Cantidad a pedir:", pedido)
    else:
        print("Articulo:", nombre, "- Stock OK, no se necesita pedir")

print("---------------------------")
print("Fin del reporte")
