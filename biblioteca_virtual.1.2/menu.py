from biblioteca import Biblioteca
from usuario import Usuario
from administrador import Administracion
import unicodedata

def normalizar(texto):
    texto = texto.lower()
    texto = unicodedata.normalize("NFD", texto)
    return ''.join(c for c in texto if unicodedata.category(c) != 'Mn')

def mostrar_libros(libros):
    print("\n📘 Catálogo:")
    if not libros:
        print("⚠️ No hay libros en la biblioteca.")
    for i, libro in enumerate(libros, 1):
        estado = "Disponible ✅" if libro.disponible else "Prestado ❌"
        print(f"{i}. {libro.titulo} ({libro.autor}) - {estado}")

def mostrar_inicio(biblioteca):
    print("===========================================")
    print("📚 BIENVENIDO AL SISTEMA DE BIBLIOTECA 📚")
    print("===========================================")
    nombre = input("Ingrese su nombre de usuario: ").strip()
    usuario = biblioteca.registrar_usuario(nombre)
    
    if hasattr(usuario, "registrar_ingreso"):
        usuario.registrar_ingreso()
    
    return usuario

def ejecutar_menu(biblioteca):
    usuario_actual = mostrar_inicio(biblioteca)

    while True:
        print("\n📚 Menú principal")
        print("1. Buscar libro por palabra clave")
        print("2. Ver todos los libros")
        print("3. Cambiar de usuario")
        print("4. Acceso administrador")
        print("5. Salir")

        opcion = input("Seleccione opción: ").strip()

        if opcion == "1":
            palabra = input("🔍 Palabra clave: ").strip()
            clave = normalizar(palabra)
            resultados = biblioteca.buscar_libros(clave)

            if not resultados:
                print("⚠️ No se encontraron coincidencias.")
                continue

            print("\n📖 Resultados:")
            for i, libro in enumerate(resultados, 1):
                estado = "Disponible ✅" if libro.disponible else "Prestado ❌"
                print(f"{i}. {libro.titulo} ({libro.autor}) - {estado}")

            seleccion = input("\nSeleccione número o 'n' para cancelar: ").lower()
            if seleccion == "n":
                continue

            try:
                idx = int(seleccion) - 1
                libro_elegido = resultados[idx]
                if libro_elegido.disponible:
                    confirmar = input("¿Desea pedirlo prestado? (SI/NO): ").strip().lower()
                    if confirmar == "si":
                        biblioteca.prestar_libro(usuario_actual, libro_elegido)
                    else:
                        print("✅ Libro no solicitado.")
                else:
                    print("⚠️ El libro ya está prestado.")
            except (ValueError, IndexError):
                print("⚠️ Selección inválida.")

        elif opcion == "2":
            mostrar_libros(biblioteca.libros)

        elif opcion == "3":
            usuario_actual = mostrar_inicio(biblioteca)

        elif opcion == "4":
            ruta_json = "biblioteca_virtual_json/libros.json"
            admin = Administracion(biblioteca, ruta_json)
            admin.menu()

        elif opcion == "5":
            print("👋 ¡Hasta luego!")
            break

        else:
            print("⚠️ Opción no válida.")