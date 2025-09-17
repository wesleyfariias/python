
estoque = { 

    "Caderno universitário": 50, 

    "Caneta azul": 120, 

    "Borracha branca": 30 

} 

produto = input("Digite o nome do produto que deseja atualizar a quantidade: ")

nova_quantidade = int(input("Digite a nova quantidade: "))

if produto in estoque:

    estoque[produto] = nova_quantidade

    print(f"A quantidade do produto '{produto}' foi atualizada para {nova_quantidade}.")