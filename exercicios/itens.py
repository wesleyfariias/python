itens_laura = set(input("Digite os itens da lista de compras da Laura, separados por vírgula: ").lower().split(","))
itens_ana = set(input("Digite os itens da lista de compras da Ana, separados por vírgula: ").lower().split(","))

comuns = itens_laura.intersection(itens_ana)

exclusivo_laura = itens_laura.difference(itens_ana)
exclusivo_ana = itens_ana.difference(itens_laura)


print("Itens comuns nas duas listas:", comuns)
print("Itens exclusivos da lista da Laura:", exclusivo_laura)
