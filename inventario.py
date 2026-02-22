import os


class Inventario:
    """Clase que gestiona el inventario de productos con persistencia en archivo."""

    def __init__(self, archivo_inventario="inventario.txt"):
        """
        Inicializa el inventario y carga los datos desde el archivo.

        Args:
            archivo_inventario (str): Nombre del archivo para almacenar el inventario
        """
        self.archivo_inventario = archivo_inventario
        self.productos = {}
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        """
        Carga los productos desde el archivo de inventario.
        Maneja excepciones de archivo no encontrado, permisos y datos corruptos.
        """
        try:
            if not os.path.exists(self.archivo_inventario):
                print(f"Archivo {self.archivo_inventario} no encontrado. Se creará uno nuevo.")
                # Crear archivo vacío
                with open(self.archivo_inventario, 'w', encoding='utf-8') as file:
                    pass
                return

            with open(self.archivo_inventario, 'r', encoding='utf-8') as file:
                lineas = file.readlines()
                productos_cargados = 0

                for linea_num, linea in enumerate(lineas, 1):
                    linea = linea.strip()
                    if not linea:  # Saltar líneas vacías
                        continue

                    try:
                        # Dividir la línea por comas
                        partes = linea.split(',')
                        if len(partes) != 4:
                            print(f"Advertencia: Línea {linea_num} ignorada - formato incorrecto")
                            continue

                        id_producto, nombre, cantidad_str, precio_str = partes

                        # Validar y convertir datos
                        try:
                            cantidad = int(cantidad_str)
                            precio = float(precio_str)
                        except ValueError:
                            print(f"Advertencia: Línea {linea_num} ignorada - datos numéricos inválidos")
                            continue

                        # Validar que los datos sean válidos
                        if cantidad < 0:
                            print(f"Advertencia: Línea {linea_num} ignorada - cantidad negativa")
                            continue

                        if precio < 0:
                            print(f"Advertencia: Línea {linea_num} ignorada - precio negativo")
                            continue

                        # Crear y agregar producto
                        producto = Producto(id_producto, nombre, cantidad, precio)
                        self.productos[id_producto] = producto
                        productos_cargados += 1

                    except Exception as e:
                        print(f"Error procesando línea {linea_num}: {e}")
                        continue

                print(f"Inventario cargado exitosamente. {productos_cargados} productos cargados.")

        except PermissionError:
            print(f"Error: No tiene permisos para leer el archivo {self.archivo_inventario}")
            print("El inventario iniciará vacío.")
        except Exception as e:
            print(f"Error inesperado al cargar el inventario: {e}")
            print("El inventario iniciará vacío.")

    def guardar_en_archivo(self):
        """
        Guarda todos los productos en el archivo de inventario.
        Maneja excepciones de permisos y otros errores de escritura.

        Returns:
            bool: True si se guardó exitosamente, False en caso contrario
        """
        try:
            with open(self.archivo_inventario, 'w', encoding='utf-8') as file:
                for producto in self.productos.values():
                    file.write(producto.to_file_format())
            return True
        except PermissionError:
            print(f"Error: No tiene permisos para escribir en el archivo {self.archivo_inventario}")
            return False
        except Exception as e:
            print(f"Error inesperado al guardar el inventario: {e}")
            return False

    def añadir_producto(self, id_producto, nombre, cantidad, precio):
        """
        Añade un nuevo producto al inventario y guarda en archivo.

        Args:
            id_producto (str): Identificador único del producto
            nombre (str): Nombre del producto
            cantidad (int): Cantidad disponible
            precio (float): Precio del producto

        Returns:
            bool: True si se añadió exitosamente, False en caso contrario
        """
        try:
            if id_producto in self.productos:
                print(f"Error: Ya existe un producto con ID '{id_producto}'")
                return False

            # Validar datos
            if not id_producto or not nombre:
                print("Error: ID y nombre no pueden estar vacíos")
                return False

            if cantidad < 0:
                print("Error: La cantidad no puede ser negativa")
                return False

            if precio < 0:
                print("Error: El precio no puede ser negativo")
                return False

            # Crear y añadir producto
            nuevo_producto = Producto(id_producto, nombre, cantidad, precio)
            self.productos[id_producto] = nuevo_producto

            # Guardar en archivo
            if self.guardar_en_archivo():
                print(f"Producto '{nombre}' añadido exitosamente al inventario y guardado en archivo.")
                return True
            else:
                # Si falla al guardar, revertir el cambio
                del self.productos[id_producto]
                print("Error: No se pudo guardar en el archivo. Producto no añadido.")
                return False

        except Exception as e:
            print(f"Error inesperado al añadir producto: {e}")
            return False

    def eliminar_producto(self, id_producto):
        """
        Elimina un producto del inventario por su ID y actualiza el archivo.

        Args:
            id_producto (str): ID del producto a eliminar

        Returns:
            bool: True si se eliminó exitosamente, False en caso contrario
        """
        try:
            if id_producto not in self.productos:
                print(f"Error: No se encontró producto con ID '{id_producto}'")
                return False

            nombre_producto = self.productos[id_producto].get_nombre()

            # Eliminar producto
            del self.productos[id_producto]

            # Guardar en archivo
            if self.guardar_en_archivo():
                print(f"Producto '{nombre_producto}' eliminado exitosamente del inventario.")
                return True
            else:
                # Si falla al guardar, restaurar el producto
                print("Error: No se pudo actualizar el archivo. Cambios revertidos.")
                return False

        except Exception as e:
            print(f"Error inesperado al eliminar producto: {e}")
            return False

    def actualizar_producto(self, id_producto, nombre=None, cantidad=None, precio=None):
        """
        Actualiza los datos de un producto existente.

        Args:
            id_producto (str): ID del producto a actualizar
            nombre (str, optional): Nuevo nombre
            cantidad (int, optional): Nueva cantidad
            precio (float, optional): Nuevo precio

        Returns:
            bool: True si se actualizó exitosamente, False en caso contrario
        """
        try:
            if id_producto not in self.productos:
                print(f"Error: No se encontró producto con ID '{id_producto}'")
                return False

            producto = self.productos[id_producto]

            # Validar y actualizar datos
            if nombre is not None and nombre:
                producto.set_nombre(nombre)

            if cantidad is not None:
                if cantidad < 0:
                    print("Error: La cantidad no puede ser negativa")
                    return False
                producto.set_cantidad(cantidad)

            if precio is not None:
                if precio < 0:
                    print("Error: El precio no puede ser negativo")
                    return False
                producto.set_precio(precio)

            # Guardar en archivo
            if self.guardar_en_archivo():
                print(f"Producto con ID '{id_producto}' actualizado exitosamente.")
                return True
            else:
                print("Error: No se pudo guardar en el archivo. Cambios revertidos.")
                return False

        except Exception as e:
            print(f"Error inesperado al actualizar producto: {e}")
            return False

    def buscar_producto_por_id(self, id_producto):
        """Busca un producto por su ID."""
        return self.productos.get(id_producto)

    def buscar_productos_por_nombre(self, nombre):
        """Busca productos que contengan el nombre especificado."""
        resultados = []
        for producto in self.productos.values():
            if nombre.lower() in producto.get_nombre().lower():
                resultados.append(producto)
        return resultados

    def mostrar_todos_los_productos(self):
        """Muestra todos los productos en el inventario."""
        if not self.productos:
            print("El inventario está vacío.")
            return

        print("\n" + "=" * 60)
        print("INVENTARIO COMPLETO")
        print("=" * 60)
        for producto in self.productos.values():
            print(producto)
        print(f"Total de productos: {len(self.productos)}")
        print("=" * 60)