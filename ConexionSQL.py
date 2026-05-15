import mysql.connector

def Iniciar_Conexion():
    Conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="Biblioteca"
    )
    return Conexion

def Agregar_Libro(Nombre_Libro):
    Conexion = Iniciar_Conexion()
    cursor = Conexion.cursor()
    cursor.execute("INSERT INTO Libros (Nombre) VALUES (%s)", (Nombre_Libro,))
    Conexion.commit()
    cursor.close()
    Conexion.close()

def Eliminar_Libro(Nombre_Libro):
    Conexion = Iniciar_Conexion()
    cursor = Conexion.cursor()
    cursor.execute("DELETE FROM Libros Where Nombre = %s", (Nombre_Libro,))
    Conexion.commit()
    cursor.close()
    Conexion.close()

def Mostrar_Libro():
    Conexion = Iniciar_Conexion()
    cursor = Conexion.cursor()
    cursor.execute("SELECT Nombre FROM Libros")
    Resultados = cursor.fetchall()
    Conexion.commit()
    cursor.close()
    Conexion.close()
    return [fila[0] for fila in Resultados]