import sqlite3

def connect():
    conn = sqlite3.connect('Galdino.db')
    return conn


def criar_tabela_estudantes():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS estudantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL
        )
        '''
    )
    conn.commit()
    conn.close()

def criar_tabela_matricula():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS matriculas (
            id INTEGER PRIMARY KEY,
            nome_disciplina TEXT NOT NULL,
            estudante_id INTEGER,
            FOREIGN KEY (estudante_id) REFERENCES estudantes (id)
        )
        '''
    )
    conn.commit()
    conn.close()



def criar_estudante(nome, idade):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        '''
        INSERT INTO estudantes (nome, idade) VALUES (?, ?)
        ''',
        (nome, idade)
    )
    conn.commit()
    conn.close()


def listar_estudantes():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        '''
        SELECT * FROM estudantes
        '''
    )
    estudantes = cursor.fetchall()
    for estudande in estudantes:
        print(estudande)
    
    conn.commit()
    conn.close()

def criar_matricula(nome_disciplina, estudante_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        '''
        INSERT INTO matriculas (nome_disciplina, estudante_id) VALUES (?, ?)
        ''',
        (nome_disciplina, estudante_id)
    )
    conn.commit()
    conn.close()

def listar_matriculas():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute('''
                SELECT matriculas.id, estudantes.nome, matriculas.nome_disciplina
                FROM matriculas
                JOIN estudantes ON matriculas.estudante_id = estudantes.id
                '''
                   )
    matriculas = cursor.fetchall()
    for matricula in matriculas:
        print(matricula)
    conn.close()