from pymongo import MongoClient

client = MongoClient('localhost', 27017)
db = client['escola']

db.alunos.insert_one({"nome": "Ronaldo", "idade": 50})

for aluno in db.alunos.find():
    print(aluno)
