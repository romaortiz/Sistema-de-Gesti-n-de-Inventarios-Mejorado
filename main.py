def mostrar_menu():
    """Muestra el menú principal del sistema."""
    print("\n" + "=" * 50)
    print("SISTEMA DE GESTIÓN DE INVENTARIOS")
    print("=" * 50)
    print("1. Añadir nuevo producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto por ID")
    print("5. Buscar productos por nombre")
    print("6. Mostrar todos los productos")
    print("7. Salir")
    print("=" * 50)


def obtener_entero(mensaje):
    """Obtiene un número entero válido del usuario."""
    while True:
        try:
            valor = input(mensaje)
            if not valor:
                return None
            return int(valor)
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")


def obtener_flotante(mensaje):
    """Obtiene un número decimal válido del usuario."""
    while True:
        try:
            valor = input(mensaje)
            if not valor:
                return None
            return float(valor)
        except ValueError:
            print("Error: Debe ingresar un número decimal válido.")


def main():
    """Función principal del programa."""
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\n--- AÑADIR NUEVO PRODUCTO ---")
            id_producto = input("ID del producto: ")

            # Verificar si ya existe
            if inventario.buscar_producto_por_id(id_producto):
                print(f"Error: Ya existe un producto con ID '{id_producto}'")
                continue

            nombre = input("Nombre del producto: ")
            cantidad = obtener_entero("Cantidad: ")
            if cantidad is None:
                print("Operación cancelada.")
                continue

            precio = obtener_flotante("Precio: $")
            if precio is None:
                print("Operación cancelada.")
                continue

            inventario.añadir_producto(id_producto, nombre, cantidad, precio)

        elif opcion == "2":
            print("\n--- ELIMINAR PRODUCTO ---")
            id_producto = input("ID del producto a eliminar: ")
            inventario.eliminar_producto(id_producto)

        elif opcion == "3":
            print("\n--- ACTUALIZAR PRODUCTO ---")
            id_producto = input("ID del producto a actualizar: ")

            producto = inventario.buscar_producto_por_id(id_producto)
            if not producto:
                print(f"No se encontró producto con ID '{id_producto}'")
                continue

            print(f"Producto actual: {producto}")
            print("(Deje en blanco los campos que no desea modificar)")

            nombre = input(f"Nuevo nombre [{producto.get_nombre()}]: ")
            nombre = nombre if nombre else None

            cantidad = obtener_entero(f"Nueva cantidad [{producto.get_cantidad()}]: ")

            precio = obtener_flotante(f"Nuevo precio [${producto.get_precio()}]: ")

            inventario.actualizar_producto(id_producto, nombre, cantidad, precio)

        elif opcion == "4":
            print("\n--- BUSCAR PRODUCTO POR ID ---")
            id_producto = input("ID del producto: ")
            producto = inventario.buscar_producto_por_id(id_producto)
            if producto:
                print(f"Producto encontrado: {producto}")
            else:
                print(f"No se encontró producto con ID '{id_producto}'")

        elif opcion == "5":
            print("\n--- BUSCAR PRODUCTOS POR NOMBRE ---")
            nombre = input("Nombre o parte del nombre: ")
            resultados = inventario.buscar_productos_por_nombre(nombre)
            if resultados:
                print(f"\nSe encontraron {len(resultados)} producto(s):")
                for producto in resultados:
                    print(producto)
            else:
                print(f"No se encontraron productos con nombre que contenga '{nombre}'")

        elif opcion == "6":
            inventario.mostrar_todos_los_productos()

        elif opcion == "7":
            print("\n¡Gracias por usar el Sistema de Gestión de Inventarios!")
            break

        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 7.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario. ¡Hasta luego!")
    except Exception as e:
        print(f"\nError inesperado: {e}")
        print("El programa se cerrará.")