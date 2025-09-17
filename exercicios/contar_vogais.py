vogais = ['a', 'e', 'i', 'o', 'u']
texto = input("Digite um texto: ").lower()


def contar_vogais(texto):
    contador = 0
    for char in texto:
        if char in vogais:
            contador += 1
    return contador
print("Número de vogais no texto:", contar_vogais(texto))