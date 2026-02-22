# Sistema de Gestión de Inventarios

## Descripción
Sistema simple de gestión de inventarios para una tienda, desarrollado en Python como ejercicio de Programación Orientada a Objetos.

## Características
- **Gestión de Productos**: Añadir, eliminar, actualizar y buscar productos
- **Validación de Datos**: Control de IDs únicos y valores válidos
- **Interfaz de Consola**: Menú interactivo fácil de usar
- **Datos de Ejemplo**: Productos pre-cargados para pruebas

## Estructura del Proyecto
- `producto.py`: Define la clase Producto con sus atributos y métodos
- `inventario.py`: Implementa la clase Inventario con la lógica de negocio
- `main.py`: Interfaz de usuario y menú principal

## Cómo Ejecutar
1. Clonar el repositorio
2. Abrir en PyCharm
3. Ejecutar `main.py`

## Requisitos
- Python 3.6 o superior
- PyCharm (recomendado) o cualquier editor de texto

## Funcionalidades Detalladas
- **Añadir producto**: Verifica ID único antes de agregar
- **Eliminar producto**: Por ID con confirmación
- **Actualizar**: Permite modificar cantidad y/o precio
- **Buscar**: Búsqueda flexible por nombre (coincidencias parciales)
- **Listar**: Muestra todos los productos en formato tabular