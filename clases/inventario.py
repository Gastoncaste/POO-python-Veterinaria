class Inventario:
    def __init__(self):
        self.lista_de_productos = []  # Lista para almacenar los productos en el inventario

    def agregar_producto(self, producto):
        self.lista_de_productos.append(producto)  # Agrega un producto a la lista del inventario

    def actualizar_inventario(self, producto, cantidad):
        for prod in self.lista_de_productos:
            if prod.nombre == producto.nombre:
                prod.actualizar_cantidad(cantidad)  # Actualiza la cantidad del producto si ya existe en el inventario

    def generar_alerta(self, umbral_minimo):
        alertas = [prod.nombre for prod in self.lista_de_productos if prod.cantidad < umbral_minimo]
        return f"Productos por debajo del umbral mínimo ({umbral_minimo}): {', '.join(alertas)}" if alertas else "No hay productos por debajo del umbral mínimo."
        