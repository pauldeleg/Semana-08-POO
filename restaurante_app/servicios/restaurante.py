from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    
    def __init__(self):
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []
        
    def registrar_producto(self, producto: Producto):
        
        for p in self.productos:
            if p.codigo == producto.codigo:
                print("Ese codigo ya existe.")
                return
            
        self.productos.append(producto)
        print("Producto regustrado correctamente.")
        
    def registar_cliente(self, cliente: Cliente):
        
        for c in self.clientes:
            if c.identificación == cliente.identificación:
                print("Ese cliente ya existe.")
                return
            
        self.clientes.append(cliente)
        print("Cliente registrado correctamente.")
        
    def listar_productos(self):
        if not self.productos:
            print("No existen productos.")
            return
        
        print("\nLISTA DE PRODUCTOS")
        
        for producto in self.productos:
            print(producto.mostrar_información())
            
            
    def listar_clientes(self):
        
        if not self.clientes:
            print("No existe clientes.")
            return
        
        print("\nLISTA DE CLIENTES")
        
        for cliente in self.clientes:
            print(cliente.mostrar_información())        
                            
                     