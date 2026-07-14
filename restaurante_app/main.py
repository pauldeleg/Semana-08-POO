from modelos.bebida import Bebida
from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante

def menu():
    
    restaurante = Restaurante()
    
    while True:
        print("\n======RESTAURANTE======")
        print("1. Registar producto")
        print("2. Registar bebida")
        print("3. Registar cliente")
        print("4. Listar productos")
        print("5. Listar clientes")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            
            codigo = input("Codigo: ")
            nombre = input("Nombre: ")
            categoria = input("Categoria: ")
            precio = float (input("Precio: "))
            
            producto = Producto(
                codigo,
                nombre,
                categoria,
                precio
            )
            
            restaurante.registrar_producto(producto)
            
            
        elif opcion == "2":
            codigo = input("Codigo: ")
            nombre = input("Nombre: ")
            categoria = input("Categoria: ")
            precio = float (input("Precio: "))
            tamaño = input("Tamaño: ")
            
            bebida = Bebida(
                codigo,
                nombre,
                categoria,
                precio,
                tamaño
            )
            
            restaurante.registrar_producto(bebida)
            
        elif opcion == "3":
            idedificación = input("Identificación: ")
            nombre = input("Nombre: ")
            correo = input("Correo: ")
            
            
            cliente = Cliente(
                idedificación,
                nombre,
                correo
            )
            
            restaurante.registar_cliente(cliente)
            
            
        elif opcion == "4":
            restaurante.listar_productos()
            
        elif opcion == "5":
            restaurante.listar_clientes()
            
        elif opcion == "6":
            print("Programa finalizado.")
            break
        
        else:
            
            print("Opción invalida. ")
            
            
if __name__ == "__main__":
    menu()            
                            
                