import sqlite3

# 1. Abro el archivo y tomo el lápiz
conexion = sqlite3.connect("prueba.db")
cursor = conexion.cursor()

# 2. Creo la tabla (solo si no existe) con una columna llamada "empresa"
cursor.execute(
    "CREATE TABLE IF NOT EXISTS ofertas (nombre TEXT,puesto TEXT,estado TEXT)")

# 3. Guardo una fila nueva (el ? es un espacio vacío que se llena con "Google")
empresa = (input("ingresa el nombre de la empresa: ")).strip()
puesto = (input("ingresa el nombre del puesto: ")).strip()
estado = (input("ingresa el estado: ")).strip()
cursor.execute("INSERT INTO ofertas (nombre, puesto, estado) VALUES (?, ?, ?)",
               (empresa, puesto, estado))
conexion.commit()  # Ctrl + S
# 4. Leo todas las filas guardadas y las muestro
buscar = input("\n¿que estado quiere filtrar? ").strip()
cursor.execute("SELECT * FROM ofertas WHERE estado = ?", (buscar,))
print(f"\nOfertas en estado '{buscar}'---")
for fila in cursor.fetchall():
    print(f"- {fila[0]} | {fila[1]} | {fila[2]}")

# 5. Cierro el archivo
conexion.close()
