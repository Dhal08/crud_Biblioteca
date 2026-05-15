import Biblioteca

Usuario_Correcto = "Melany"
Contraseña_Correcta = "123"

while True:
    Usuario = input("- Ingrese el usuario: ")
    Contra = input("- Ingrese la contraseña: ")

    if Usuario == "" or Contra == "":
        print("El usuario o contraseña no pueden estar vacios.")
        continue

    if Usuario == Usuario_Correcto and Contra == Contraseña_Correcta:
        print("Acceso permitido.")
        Biblioteca.Iniciar_Programa()
        break
    else:
        print("Usuario o contraseña incorrectos.")
        print("Intente nuevamente.")