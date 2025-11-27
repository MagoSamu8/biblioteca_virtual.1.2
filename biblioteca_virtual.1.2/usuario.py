from datetime import datetime

class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.prestamos = []
        self.registro_accesos = []

    def registrar_ingreso(self):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.registro_accesos.append(f"Ingreso: {timestamp}")