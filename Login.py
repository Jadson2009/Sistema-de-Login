senha = input("registre sua senha:")
senha_nova = senha
tentativas = 0
tentativa_maxima = 3

while tentativa_maxima > tentativas:
    senha_tentativa = input("Digite sua senha para acessar:")
    if senha_tentativa == senha_nova:
        print("Acesso permitido!")
        break
    else:
        tentativas += 1
        print("Senha incorreta, tente denovo.")
    if tentativas == tentativa_maxima:
        print("Numero maximo atingido, acesso negado!")



