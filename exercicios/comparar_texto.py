texto1 = set(input("Digite o primeiro texto: ").lower().split())
texto2 = set(input("Digite o segundo texto: ").lower().split())

comuns = texto1.intersection(texto2)


print("Palavras comuns nos dois textos:", comuns)
