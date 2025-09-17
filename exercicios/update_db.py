import sqlite3

conn = sqlite3.connect('Galdino.db')
cursor = conn.cursor()

cursor.execute(
    '''
    UPDATE estudantes SET nome = ? WHERE id = ?
    ''',
    ("Leandro", 1
)
)

conn.commit()
conn.close()