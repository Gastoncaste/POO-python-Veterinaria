# Funciones para la interfaz deconsola:

from clases.cliente import Cliente
from clases.inventario import Inventario
from clases.mascota import Perro, Gato
from clases.producto import Producto
from clases.venta import Venta

def registrar_mascota():
    tipo = input("Ingrese el tipo de mascota (Perro/Gato): ").strip().lower()
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    while True:
        edad_str = input("Ingrese la edad de la mascota: ").strip()
        if edad_str.isdigit():
            edad = int(edad_str)
            break
        else:
            print("Por favor, ingrese un número entero para la edad.")
    salud = input("Estado de salud de la mascota: ").strip()
    precio = float(input("Precio de la mascota: ").strip())

    if tipo== "perro": # Crear instancia de Perro
        raza = input("Ingrese la raza del perro: ").strip()
        nivel_de_energia = input("Ingrese el nivel de energía del perro (1-10): ").strip()
        mascota = Perro(nombre, edad, salud, precio, raza, nivel_de_energia)
    elif tipo == "gato": # Crear instancia de Gato
        raza = input("Raza del gato: ").strip()
        independencia = input("Ingrese el nivel de independencia del gato (1-10): ").strip()
        mascota = Gato(nombre, edad, salud, precio, raza, independencia)
    else:
        print("Tipo de mascota no reconocido. Intente de nuevo.")
        return None
    
    return mascota

def registrar_cliente():# Crear instancia de Cliente
    nombre = input("Nombre del cliente: ").strip()
    direccion = input("Dirección del cliente: ").strip()
    telefono = input("Teléfono del cliente: ").strip()
    cliente = Cliente(nombre, direccion, telefono)
    return cliente

def registrar_producto(): # Crear instancia de Producto
    nombre = input("Nombre del producto: ").strip()
    categoria = input("Categoría del producto: ").strip()
    precio = float(input("Precio del producto: ").strip())
    cantidad = int(input("Cantidad de producto: ").strip())
    producto = Producto(nombre, categoria, precio, cantidad)
    return producto

def registrar_venta(clientes,inventario): # Crear instancia de Venta    
    nombre_cliente = input("Nombre del cliente: ").strip()
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None) # Buscar cliente por nombre, next devuelve el primer elemento que cumple la condición
    if not cliente:
        print("Cliente no encontrado.")
        return
    
    productos = []
    while True: # Bucle para añadir productos a la venta
        nombre_producto = input("Ingrese el nombre del producto (o deje vacío para finalizar): ").strip()
        if not nombre_producto: 
            break
        
        producto = next((p for p in inventario.lista_de_productos if p.nombre == nombre_producto),None) # Buscar producto por nombre
        if producto:
            productos.append(producto)
        else:
            print("Producto no encontrado en el inventario.") # Si no se encuentra el producto, se notifica al usuario

    if productos:
        venta = Venta(cliente, productos)
        venta.registrar_venta()
        print("Venta registrada exitosamente.")

    else:
        print("No se agregaron productos a la venta.")

def mostrar_menu():
    print("\n--- Menú de gestión de Patas Felices ---")
    print("1. Registrar Mascota")
    print("2. Registrar Cliente")
    print("3. Registrar Producto")
    print("4. Registrar Venta")
    print("5. Mostrar información acerca de Mascotas")
    print("6. Mostrar información acerca de Clientes")
    print("7. Mostrar información acerca de Productos")
    print("8. Generar alerta de inventario bajo")
    print("9. Salir del programa")


def main():
    mascotas = [] # Lista para almacenar mascotas, se excplica en inventario.py
    clientes = [] # Lista para almacenar clientes; se explica en inventario.py
    inventario = Inventario() # Instancia de Inventario, se explica en inventario.py

    while True: # Bucle principal del programa.
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mascota = registrar_mascota()
            if mascota:
                mascotas.append(mascota) # Agrega la mascota a la lista de mascotas
                print("Mascota registrada exitosamente.")

        elif opcion == "2":
            cliente = registrar_cliente()
            if cliente:
                clientes.append(cliente) # Agrega el cliente a la lista de clientes
                print("Cliente registrado exitosamente.")

        elif opcion == "3":
            producto = registrar_producto()
            if producto:
                inventario.agregar_producto(producto) # Agrega el producto al inventario
                print("Producto registrado exitosamente.")

        elif opcion == "4":
            registrar_venta(clientes, inventario) # Registra una venta

        elif opcion == "5":
                for mascota in mascotas:
                    print(mascota.mostrar_informacion()) # Muestra la información de cada mascota
                    if isinstance(mascota, Perro) or isinstance(mascota, Gato):
                        print(mascota.mostrar_caracteristicas()) # Muestra las características específicas de cada mascota

        elif opcion == "6":
                for cliente in clientes:
                    print(cliente.mostrar_informacion()) # Muestra la información de cada cliente
    
        elif opcion == "7":
                for producto in inventario.lista_de_productos:
                    print(producto.mostrar_informacion()) # Muestra la información de cada producto

        elif opcion == "8":
                umbral_minimo = int(input("Ingrese el umbral mínimo para la alerta de inventario bajo: ").strip()) # .strip porque es un input
                print(inventario.alerta_inventario_bajo(umbral_minimo)) # Muestra la alerta de inventario bajo

        elif opcion == "9":
            print("Saliendo del sistema. ¡Hasta luego, gracias por utilizar Paras Felices APP!")
            break
        else:
            print("Opción no válida. Intente de nuevo.")
if __name__ == "__main__":
    main()