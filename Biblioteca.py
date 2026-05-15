import ConexionSQL

def Iniciar_Programa():
    catalogo = []

    while True:
        print("Menu de Biblioteca") 
        print("1. Agregar libro")
        print("2. Eliminar libro")
        print("3. Mostrar catalogo")
        print("4. Salir del sistema")
        Opcion = input("Ingrese el numero de opcion: ")

        if Opcion == "1":
            Nombre_Libro = input("- Ingrese el nombre del libro que desea añadir: ")
            ConexionSQL.Agregar_Libro(Nombre_Libro)
            catalogo.append(Nombre_Libro)
            print("El libro a sido agregado correctamente.")

        elif Opcion == "2":
            libro = input("- Ingrese el nombre del libro que desea eliminar:")
            if libro in catalogo:
                catalogo.remove(libro)
                print("El libro a sido eliminado correctamente.")
            else:
                print("El libro ingresado no se encuentra en el catalogo.")

        elif Opcion == "3":
            if len(catalogo) == 0:
                print("El catalogo esta vacio.")
            else:                   
                print("- Listado de libros: ")
                for i, libro in enumerate(catalogo, start=1):
                    print(f"{i}. {libro}")
                print()

        elif Opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opcion no valida.")
