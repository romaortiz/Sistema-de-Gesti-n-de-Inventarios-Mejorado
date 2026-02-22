class Producto:
    """Clase que representa un producto en el inventario."""

    def __init__(self, id_producto, nombre, cantidad, precio):
        """
        Inicializa un nuevo producto.

        Args:
            id_producto (str): Identificador único del producto
            nombre (str): Nombre del producto
            cantidad (int): Cantidad disponible
            precio (float): Precio del producto
        """
        self._id_producto = id_producto
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # Getters
    def get_id(self):
        return self._id_producto

    def get_nombre(self):
        return self._nombre

    def get_cantidad(self):
        return self._cantidad

    def get_precio(self):
        return self._precio

    # Setters
    def set_nombre(self, nombre):
        self._nombre = nombre

    def set_cantidad(self, cantidad):
        if cantidad >= 0:
            self._cantidad = cantidad
        else:
            raise ValueError("La cantidad no puede ser negativa")

    def set_precio(self, precio):
        if precio >= 0:
            self._precio = precio
        else:
            raise ValueError("El precio no puede ser negativo")

    def __str__(self):
        """Representación en string del producto."""
        return f"ID: {self._id_producto} | Nombre: {self._nombre} | Cantidad: {self._cantidad} | Precio: ${self._precio:.2f}"

    def to_file_format(self):
        """Convierte el producto a formato para archivo."""
        return f"{self._id_producto},{self._nombre},{self._cantidad},{self._precio}\n"
