cpf = input("Digite o CPF (somente números): ")

if len(cpf) != 11 or not cpf.isdigit():
    print("CPF inválido. Deve conter 11 dígitos numéricos.")
else:
    soma = sum(int(cpf[i]) * (10 - i) for i in range(9))
    resto = soma % 11
    digito1 = 0 if resto < 2 else 11 - resto

    soma = sum(int(cpf[i]) * (11 - i) for i in range(10))
    resto = soma % 11
    digito2 = 0 if resto < 2 else 11 - resto

    if int(cpf[9]) == digito1 and int(cpf[10]) == digito2:
        print("CPF válido.")
    else:
        print("CPF inválido.")