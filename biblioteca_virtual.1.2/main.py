from biblioteca import Biblioteca
from menu import ejecutar_menu
import os

if __name__ == "__main__":
    ruta_json = os.path.join(os.path.dirname(__file__), "biblioteca_virtual_json", "libros.json")

    biblioteca = Biblioteca()
    biblioteca.cargar_libros_desde_json(ruta_json)
    ejecutar_menu(biblioteca)
    biblioteca.guardar_libros_en_json(ruta_json)