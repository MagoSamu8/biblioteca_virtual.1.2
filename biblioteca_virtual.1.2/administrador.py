import getpass
import unicodedata

def normalizar(texto):
    texto = unicodedata.normalize("NFD", texto.lower())
    return ''.join(c for c in texto if unicodedata.category(c) != 'Mn')

def estado(libro):
    return "Disponible ✅" if libro.disponible else "Prestado ❌"

class Administracion:
    def __init__(self, biblioteca, archivo_json, usuario_maestro="admin", password_maestro="1234"):
        self.b = biblioteca
        self.archivo = archivo_json
        self.usuario_maestro = usuario_maestro
        self.password_maestro = password_maestro

    def login(self):
        u = input("👤 Usuario administrador: ")
        p = getpass.getpass("🔐 Contraseña: ")
        return u == self.usuario_maestro and p == self.password_maestro

    def menu(self):
        if not self.login():
            print("❌ Acceso denegado.")
            return

        opciones = {
            "1": self.modificar_libro,
            "2": self.mostrar_libros,
            "3": self.mostrar_historial,
            "4": self.devolver_libro,
            "5": lambda: print("👋 Cerrando módulo administrador.")
        }

        while True:
            print("\n🔧 Menú administración")
            print("1. Modificar libro")
            print("2. Ver catálogo")
            print("3. Ver historial por usuario")
            print("4. Devolver libro")
            print("5. Salir")

            op = input("Opción: ").strip()
            if op == "5":
                opciones[op]()
                break
            elif op in opciones:
                opciones[op]()
            else:
                print("⚠️ Opción inválida.")

    def modificar_libro(self):
        print("\n📚 Modificar libros:")
        print("1. Agregar")
        print("2. Borrar")
        print("3. Volver")
        op = input("Opción: ").strip()

        if op == "1":
            t = input("📖 Título: ").strip()
            a = input("✍️ Autor: ").strip()
            from libro import Libro
            self.b.libros.append(Libro(t, a, True))
        elif op == "2":
            t = normalizar(input("🗑️ Título a borrar: ").strip())
            encontrados = [l for l in self.b.libros if normalizar(l.titulo) == t]
            if encontrados:
                self.b.libros.remove(encontrados[0])
                print(f"🗑️ Libro eliminado: {encontrados[0].titulo}")
            else:
                print("⚠️ Libro no encontrado.")
        self.b.guardar_libros_en_json(self.archivo)

    def mostrar_libros(self):
        print("\n📘 Catálogo completo:")
        for i, libro in enumerate(self.b.libros, 1):
            print(f"{i}. {libro.titulo} ({libro.autor}) - {estado(libro)}")

    def mostrar_historial(self):
        print("\n📊 Historial por usuario:")
        for u in self.b.usuarios:
            print(f"\n👤 {u.nombre}")
            print("📚 Prestados:", ', '.join(f"{l.titulo}" for l in u.prestamos) or "Ninguno")
            if hasattr(u, "registro_accesos"):
                print("📜 Accesos:")
                for r in u.registro_accesos:
                    print(f"   - {r}")

    def devolver_libro(self):
        nombre = input("👤 Usuario: ").strip()
        usuarios = [u for u in self.b.usuarios if u.nombre == nombre]
        if not usuarios:
            print("⚠️ Usuario no encontrado."); return

        u = usuarios[0]
        if not u.prestamos:
            print("⚠️ No tiene libros prestados."); return

        for i, libro in enumerate(u.prestamos, 1):
            print(f"{i}. {libro.titulo} ({libro.autor})")

        s = input("Número de libro a devolver ('n' cancelar): ").lower()
        if s == "n": return

        try:
            l = u.prestamos[int(s)-1]
            self.b.devolver_libro(u, l)
            self.b.guardar_libros_en_json(self.archivo)
        except:
            print("⚠️ Selección inválida.")