dicionario_produtos = {}

for i in range(3):

    nome = input("digite o nome do produto: ")
    quantidade = int(input("digite o quantidade do produto: "))
    dicionario_produtos[nome] = quantidade


print(f'Dicionário de produtos: {dicionario_produtos}')