aluno = input("Digite o nome do aluno: ")
nota = float(input("Digite a nota do aluno: "))

dict_alunos = {aluno: nota}

with open('notas_alunos.csv', 'a') as f:
    for aluno, nota in dict_alunos.items():
        f.write(f'{aluno},{nota}\n')



