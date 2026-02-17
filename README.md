#  Gestor Inteligente de Clientes (GIC)

Este proyecto desarrollado en Python bajo el paradigma de **Programación Orientada a Objetos (POO)** Para la empresa SolutionTech busca implementar una solución simple y escalable en el tiempo para la organización de la base de datos de sus clientes.

El sistema permite gestionar clientes en memoria y registrar automáticamente todas las operaciones realizadas en un archivo de log, garantizando trazabilidad y control sobre los movimientos.

Para este objetivo, se desarrolla una aplicación de consola que permite:

- Gestionar clientes en memoria.
- Aplicar herencia, encapsulación y polimorfismo.
- Validar datos ingresados por el usuario.
- Generar un archivo de log (`registro.txt`) que registre cada acción o error ocurrido.

---

## UML

El diagrama UML modela un sistema de gestión de clientes estructurado en tres clases principales.

`GestorClientes` actúa como controlador central. Administra una lista de objetos `Cliente`, maneja la persistencia (carga y guardado) y registra las acciones en el archivo de log.

La clase base `Cliente` define los atributos fundamentales:

- nombre  
- RUT  
- email  
- teléfono  

También incluye sus métodos de acceso y actualización, aplicando encapsulamiento.

`ClienteCorporativo`, por ejemplo,  hereda de `Cliente` y amplía su funcionalidad incorporando:

- nombre comercial  
- descuento  

La relación de herencia permite aplicar polimorfismo dentro del sistema y evita duplicación de código.

El diseño modular facilita la separación de responsabilidades, la escalabilidad y el mantenimiento futuro del sistema.

---

## Arquitectura del Proyecto

El sistema está organizado en 4 módulos principales:

---

### 1. `cliente.py`

Este módulo contiene la estructura orientada a objetos:

- Clase base `Cliente`
- Subclases:
  - `ClienteRegular`
  - `ClienteCorporativo`
  - `ClientePremium`

Aquí se implementan:

- Herencia
- Polimorfismo (`__str__`)
- Encapsulamiento
- Atributos específicos por tipo de cliente (puntos, descuento, cashback, etc.)

---

### 2.  `gestor.py`

Contiene la clase `GestorClientes`, responsable de:

- Agregar clientes
- Buscar clientes
- Eliminar clientes
- Listar clientes
- Verificar RUT duplicado
- Registrar operaciones en `registro.txt`

Para esto último se utiliza el código siguiente:

with open("registro.txt", "a", encoding="utf-8") as archivo:
    archivo.write(mensaje)

El sistema utiliza la estructura with open ()  en modo append ("a") para registrar automáticamente cada operación en el archivo registro.txt.
Este modo permite agregar nueva información sin sobrescribir el historial previo, garantizando la persistencia y trazabilidad de las acciones realizadas.


### 3. `validaciones.py`

Centraliza todas las validaciones del sistema:

- Nombre
- RUT
- Email
- Teléfono
- Puntos
- Descuento
- Cashback

Se utilizan excepciones (`ValueError`) para mantener la robustez del sistema.

---

### 4️. `main.py`

Punto de entrada del sistema.

Incluye:

- Menú interactivo en consola
- Flujo principal del programa
- Manejo de excepciones (`try-except`)
- Integración de todos los módulos

---

## Sistema de Logs

Cada operación genera un registro automático en registro.txt

Ejemplo:


Cliente Juan Pérez agregado exitosamente.
Cliente con RUT 12345678-9 eliminado correctamente.
ERROR: Intento de crear cliente con RUT inválido.

Esto asegura trazabilidad y auditoría del sistema.

---

##  Validaciones y Robustez

El sistema:

- Captura errores mediante `try-except`
- Evita duplicidad de RUT
- Registra acciones exitosas y errores
- No finaliza abruptamente ante entradas inválidas

---

##  Notas sobre el diseño 

El sistema cumple con los requerimientos del módulo, implementando una estructura coherente con el modelo UML, validaciones robustas y un mecanismo de registro persistente que asegura la trazabilidad de todas las operaciones.

El diseño modular permite futuras mejoras como integración con bases de datos o una interfaz gráfica.

Durante la programación y diseño del sistema, poco a poco se encontraron pequeños puntos de mejora, sobre todo pensando en la experiencia usuario, ya que en un principio no existían validaciones que permitieran la coherencia de los datos y daba espacio a disonancias y discrepancias al momento del ingreso de clientes.

Poco a poco se fueron agregando validaciones que permitieran, finalmente, asociar cada cliente con un único RUT, no permitiendo generar más de un cliente asociado a cada cédula.

Además, se modificaron y agregaron validaciones durante el ingreso de nuevos clientes, ya que en un inicio el código permite ingresar información errónea sólo para finalmente toda la información no se guardara debido a un error en el ingreso del correo.

Durante el desarrollo del sistema, varias decisiones surgieron a partir de la mejora progresiva de la experiencia de uso y la robustez del programa. Inicialmente, el flujo funcionaba correctamente, pero al probar distintos escenarios se detectó que la experiencia del usuario no era óptima y que faltaban validaciones más estrictas. Por ejemplo, fue necesario centralizar las validaciones en validaciones.py utilizando excepciones como raise ValueError(...), lo que permitió capturar errores con bloques try-except en main.py sin que el sistema se detuviera abruptamente.

También se decidió separar claramente las responsabilidades: cliente.py modela la lógica de negocio mediante herencia (class ClienteRegular(Cliente):), mientras que gestor.py centraliza la administración y el registro de actividad utilizando with open("registro.txt", "a", encoding="utf-8") as archivo: para garantizar persistencia sin sobrescribir datos. A medida que el sistema evoluciona, se incorporaron mejoras como nuevos tipos de clientes y atributos diferenciados (por ejemplo, cashback), permitiendo que el diseño creciera sin romper la estructura original.
