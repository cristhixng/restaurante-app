class Cliente:

    
    def __init__(self, nombre, identificacion, telefono):
        self.nombre = nombre
        self.identificacion = identificacion
        self.telefono = telefono

    # Método para mostrar los datos del cliente
    def __str__(self):
        return f"Cliente: {self.nombre} | Identificacion: {self.identificacion} | Telefono: {self.telefono}"
