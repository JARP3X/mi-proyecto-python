import sqlite3
conexion = sqlite3.connect("data/empleados.db")
cursor = conexion.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS empleados (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        edad INTEGER,
        departamento TEXT,
        salario REAL
    )
""")
conexion.commit()
conexion.close()
print("Base de datos lista y tabla 'empleados' creada.")