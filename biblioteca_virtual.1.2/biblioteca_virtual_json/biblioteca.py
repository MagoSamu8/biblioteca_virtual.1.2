from libro import Libro
from usuario import Usuario
import json

class Biblioteca:
    def __init__(self):
        self.libros = []
        self.usuarios = []

    def cargar_libros_desde_json(self, archivo_json):
        try:
            with open(archivo_json, "r", encoding="utf-8") as f:
                datos = json.load(f)

            self.libros = []
            for item in datos:
                titulo = item.get("titulo")
                autor = item.get("autor")
                disponible = item.get("disponible", True)

                if titulo and autor:
                    self.libros.append(Libro(titulo, autor, disponible))
                else:
                    print(f"⚠️ Entrada inválida en JSON (faltan campos): {item}")

            print("📚 Libros cargados desde JSON.")
        except FileNotFoundError:
            print("⚠️ Archivo JSON no encontrado. Se iniciará con la lista vacía.")
        except json.JSONDecodeError:
            print("❌ Error de formato en el archivo JSON. Revise la estructura.")

    def guardar_libros_en_json(self, archivo_json):
        datos = [
            {
                "titulo": libro.titulo,
                "autor": libro.autor,
                "disponible": libro.disponible
            } for libro in self.libros
        ]
        try:
            with open(archivo_json, "w", encoding="utf-8") as f:
                json.dump(datos, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"❌ Error al guardar el archivo JSON: {e}")

    def registrar_usuario(self, nombre):
        if any(u.nombre == nombre for u in self.usuarios):
            print(f"⚠️ El usuario '{nombre}' ya existe.")
        else:
            nuevo = Usuario(nombre)
            self.usuarios.append(nuevo)
            print(f"👤 Usuario '{nombre}' registrado.")
        return next(u for u in self.usuarios if u.nombre == nombre)

    def buscar_libros(self, palabra):
        palabra = palabra.lower()
        return [
            libro for libro in self.libros
            if palabra in libro.titulo.lower() or palabra in libro.autor.lower()
        ]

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