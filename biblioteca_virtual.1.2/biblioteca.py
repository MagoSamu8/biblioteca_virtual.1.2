from libro import Libro
from usuario import Usuario
import json

class Biblioteca:
    def __init__(self):
        self.libros = []
        self.usuarios = []

    def cargar_libros_desde_json(self, archivo):
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                datos = json.load(f)
            self.libros = [
                Libro(item.get("titulo"), item.get("autor"), item.get("disponible", True))
                for item in datos if item.get("titulo") and item.get("autor")
            ]
            print("📚 Libros cargados desde JSON.")
        except FileNotFoundError:
            print("⚠️ Archivo JSON no encontrado. Se iniciará con la lista vacía.")
        except json.JSONDecodeError:
            print("❌ Error de formato en el archivo JSON.")

    def guardar_libros_en_json(self, archivo):
        try:
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump([vars(libro) for libro in self.libros], f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"❌ Error al guardar JSON: {e}")

    def registrar_usuario(self, nombre):
        usuario = next((u for u in self.usuarios if u.nombre == nombre), None)
        if usuario:
            print(f"⚠️ El usuario '{nombre}' ya existe.")
            return usuario
        nuevo = Usuario(nombre)
        nuevo.registrar_ingreso() if hasattr(nuevo, "registrar_ingreso") else None
        self.usuarios.append(nuevo)
        print(f"👤 Usuario '{nombre}' registrado.")
        return nuevo

    def buscar_libros(self, palabra):
        p = palabra.lower()
        return [l for l in self.libros if p in l.titulo.lower() or p in l.autor.lower()]

    def prestar_libro(self, usuario, libro):
        if libro.disponible:
            libro.disponible = False
            usuario.prestamos.append(libro)
            print(f"📖 '{libro.titulo}' prestado a {usuario.nombre}.")
        else:
            print("⚠️ El libro ya está prestado.")

    def devolver_libro(self, usuario, libro):
        if libro in usuario.prestamos:
            libro.disponible = True
            usuario.prestamos.remove(libro)
            print(f"📦 '{libro.titulo}' devuelto por {usuario.nombre}.")
        else:
            print("⚠️ El usuario no tiene ese libro prestado.")