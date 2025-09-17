import sqlite3

conn = sqlite3.connect('Galdino.db')
cursor = conn.cursor()


# cursor.execute(
#     '''
#     INSERT INTO estudantes (nome, idade) VALUES (?, ?)
#     ''',
#     ("Joana", 22)
# )

cursor.execute(
    '''
    INSERT INTO disciplinas (nome_disciplina, estudante_id) VALUES (?, ?)
    ''',
    ("Matemática", 1)
)
   
conn.commit()
conn.close()