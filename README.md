# Restaurante App

## Nombre del estudiante

**Jonnathan Paul Deleg Condo** 

---

# Descripción del sistema

Restaurante App es una aplicación desarrollada en Python utilizando Programación Orientada a Objetos (POO). El sistema permite registrar y listar productos, bebidas y clientes mediante un menú interactivo ejecutado desde la consola.

El proyecto está organizado de forma modular para separar las responsabilidades de cada clase y facilitar el mantenimiento del código. Además, se aplican los principios SOLID, utilizando herencia y polimorfismo para lograr un diseño más flexible y reutilizable.

---

# Estructura del proyecto

```
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
```

---

# Responsabilidad de cada clase

## Producto

Representa un producto general del restaurante. Contiene la información común de todos los productos, como código, nombre, categoría y precio, además del método `mostrar_informacion()` para visualizar sus datos.

## Bebida

Representa una bebida del restaurante. Esta clase hereda de `Producto` y añade información específica, como el tamaño. También sobrescribe el método `mostrar_informacion()` para incluir ese atributo adicional.

## Cliente

Representa a un cliente registrado en el sistema. Almacena su identificación, nombre y correo electrónico, además de proporcionar un método para mostrar su información.

## Restaurante

Es la clase encargada de administrar el funcionamiento del sistema. Gestiona el registro y listado de productos y clientes, valida que no existan códigos o identificaciones repetidas y mantiene las colecciones de datos.

---

# Relación entre Producto y Bebida

La clase **Bebida** hereda de la clase **Producto**, lo que significa que reutiliza todos sus atributos y comportamientos generales, agregando únicamente la información propia de una bebida.

Gracias a esta relación de herencia, una bebida puede ser tratada como un producto dentro del sistema, permitiendo almacenar ambos tipos de objetos en una misma colección y simplificando la administración del restaurante.

---

# Principios SOLID aplicados

## SRP (Single Responsibility Principle)

Cada clase tiene una única responsabilidad:

- **Producto** representa la información de un producto.
- **Bebida** representa una bebida.
- **Cliente** representa los datos de un cliente.
- **Restaurante** administra las operaciones del sistema.
- **main.py** únicamente se encarga de la interacción con el usuario.

---

## OCP (Open/Closed Principle)

El sistema está abierto para extenderse, pero cerrado para modificarse. Es posible agregar nuevas clases que hereden de `Producto` (por ejemplo, Postre o Plato Principal) sin realizar cambios en la clase `Restaurante`.

---

## LSP (Liskov Substitution Principle)

Los objetos de tipo **Bebida** pueden utilizarse en cualquier lugar donde se espere un objeto de tipo **Producto**, ya que ambos comparten el mismo comportamiento mediante el método `mostrar_informacion()`. Esto permite que la clase `Restaurante` trabaje con todos los productos sin comprobar su tipo específico.

---

# Instrucciones de ejecución

1. Abrir una terminal o consola.
2. Ubicarse en la carpeta principal del proyecto.
3. Ejecutar el programa con el siguiente comando:

```bash
python main.py
```

Si el sistema utiliza Python 3:

```bash
python3 main.py
```

4. Utilizar el menú interactivo para registrar productos, bebidas y clientes, así como listar la información almacenada.

---

# Reflexión

El desarrollo de este proyecto permitió comprender la importancia de diseñar aplicaciones organizadas y fáciles de mantener. La separación de responsabilidades entre las clases hace que el código sea más claro y sencillo de modificar. Además, el uso de herencia y polimorfismo evita la duplicación de código y facilita la incorporación de nuevas funcionalidades sin afectar el funcionamiento existente. Aplicar los principios SOLID contribuye a desarrollar sistemas más escalables, reutilizables y preparados para futuros cambios.