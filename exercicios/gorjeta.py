conta = float(input("Qual o valor da conta? R$ "))
gorjeta = float(input("Qual a porcentagem da gorjeta? "))


valor_gorjeta = conta * (gorjeta / 100)

print(f"valor da gorjeta: R$ {valor_gorjeta:.2f}")
print(f'Valor total: R$ {conta + valor_gorjeta:.2f}')