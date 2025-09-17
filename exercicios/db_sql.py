import sqlite3

conn = sqlite3.connect("Galdino.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    idade INTEGER
)
""")

cursor.execute(
    "INSERT INTO alunos (nome, idade) VALUES (?, ?)", ("Galdino", 50)
)

conn.commit()

cursor.execute("SELECT * FROM alunos")
print(cursor.fetchall())

conn.close()