import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

load_dotenv()  # Cargar variables de entorno desde .env

try:
    cnx = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )
    print("Conectado a:", cnx.server_host,
          "- Versión:", cnx.server_info)
except Error as e:
    print("Error de conexión:", e)

# Recuperar y mostrar todos los registros de la tabla Persona
cursor = cnx.cursor()
cursor.execute("SELECT * FROM Persona")
registros = cursor.fetchall()
print("Registros en la tabla Persona:")
for registro in registros:
    print(registro)

# Insertar un nuevo registro en la tabla Persona
cursor = cnx.cursor()
sql = "INSERT INTO Persona (id, nombre, empresa) VALUES (%s, %s, %s)"
valores = (13, "Ana García", "Empresa ABC")
cursor.execute(sql, valores)
cnx.commit()

print("Filas insertadas:", cursor.rowcount)

# Actualizar el registro con id=13

sql = "UPDATE Persona SET nombre = %s, empresa = %s WHERE id = %s"
valores = ("Luis Martínez", "Empresa XYZ", 13)
cursor.execute(sql, valores)
cnx.commit()

print("Filas actualizadas:", cursor.rowcount)

# Eliminar el registro con id=13
sql = "DELETE FROM Persona WHERE id = %s"
valores = (13,)
cursor.execute(sql, valores)
cnx.commit()

print("Filas eliminadas:", cursor.rowcount)

# Cerrar la conexión
cursor.close()
cnx.close()