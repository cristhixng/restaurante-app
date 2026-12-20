
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante



restaurante = Restaurante("Delicias Ecuatorianas")



producto1 = Producto("Empanada de pollo", 1.50, "Comida rapida")
producto2 = Producto("Pizza familiar", 12.00, "Comida italiana")
producto3 = Producto("Jugo natural", 2.00, "Bebidas")


cliente1 = Cliente("Cristhian Gualli", "0604482745", "0996660208")
cliente2 = Cliente("Maria Lopez", "0607654321", "0987654321")



restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)


# Agregamos los clientes al restaurante
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)


# Mostramos la informacion del restaurante
print("================================")
print(restaurante)
print("================================")


# Mostramos los registros
restaurante.mostrar_productos()
restaurante.mostrar_clientes()


print("\nSistema ejecutado correctamente.")
