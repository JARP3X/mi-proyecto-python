import sqlite3

def conectar():
    return sqlite3.connect("data/empleados.db")

def crear_tabla():
    con = conectar()
    cursor = con.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS empleados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            edad INTEGER,
            departamento TEXT,
            salario REAL
        )
    """)
    con.commit()
    con.close()

def insertar_empleado(nombre, edad, departamento, salario):
    con = conectar()
    cursor = con.cursor()
    cursor.execute("""
        INSERT INTO empleados (nombre, edad, departamento, salario)
        VALUES (?, ?, ?, ?)
    """, (nombre, edad, departamento, salario))
    con.commit()
    con.close()

def ver_empleados():
    con = conectar()
    cursor = con.cursor()
    filas = cursor.execute("SELECT * FROM empleados").fetchall()
    con.close()
    print("Empleados en la base de datos:")
    for fila in filas:
        print(fila)

# ── Aquí es donde el programa arranca ──
crear_tabla()
ver_empleados()