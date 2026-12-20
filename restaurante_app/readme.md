Sistema de Gestión de Restaurante en Python

1. Datos del estudiante

Nombre: Cristian Alex Gualli Guaman

Asignatura: Programación Orientada a Objetos

Actividad: Semana 4 - Organización modular de un proyecto Python aplicando Programación Orientada a Objetos.

2. Descripción del sistema

El presente proyecto consiste en el desarrollo de un sistema básico de gestión de restaurante utilizando el lenguaje de programación Python y los principios de la Programación Orientada a Objetos (POO).

El sistema permite representar los productos que ofrece un restaurante y registrar la información de sus clientes. Además, cuenta con una clase encargada de administrar los productos y clientes mediante diferentes métodos.

Para su desarrollo se implementaron clases, objetos, constructores, atributos, métodos y el método especial __str__(), permitiendo organizar la información y mostrar los registros en la consola.

3. Estructura del proyecto

El proyecto se encuentra organizado en diferentes carpetas y archivos, separando las responsabilidades de cada componente.

restaurante_app/
│
├── modelos/
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   └── restaurante.py
│
└── main.py

README.md

Descripción de los archivos:

producto.py: contiene la clase Producto, encargada de representar los platos y bebidas del restaurante, almacenando su nombre, precio y categoría.

cliente.py: contiene la clase Cliente, que permite registrar información como el nombre, identificación y teléfono de los clientes.

restaurante.py: contiene la clase Restaurante, responsable de administrar los productos y clientes registrados mediante métodos específicos.

main.py: es el archivo principal del programa, donde se crean los objetos, se realizan los registros y se ejecutan los métodos para mostrar la información.

4. Reflexión sobre la organización modular

La organización modular del software es importante porque permite distribuir el código en diferentes archivos según las funciones que cumple cada uno. Esto facilita la comprensión del programa, evita concentrar todas las instrucciones en un solo archivo y permite realizar modificaciones de manera más ordenada.

Asimismo, separar las responsabilidades ayuda a mantener una mejor organización del proyecto, facilita la reutilización del código y permite que el desarrollo y mantenimiento de los programas sean más sencillos.

Mediante esta actividad se pudo comprender la importancia de aplicar la Programación Orientada a Objetos y organizar un proyecto Python utilizando módulos e importaciones para conectar las diferentes clases.