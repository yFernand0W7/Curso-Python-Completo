# Operadores de Atribuiçaõ e Combinação de Operadores Lógicos

numero = 1
numero += 1
print(numero)

numero = 10
numero /= 2
print(numero)

num = 20
booleana = (num == 10)
print(booleana)

num = 10
booleana = (num != 10)
print(booleana)

num1 = 10
num2 = 20
e_maior = num1 > num2
print(e_maior)

num = 5
boolean = num > 0 and num < 10
print(boolean)

num = 10.1
boolean = type(num) == float and (num == 10.1 or num == 20.2)
print(boolean)

# Atividade

media = 0
prova = 0
media = int(input('Qual foi sua média nesta matéria? '))
prova = int(input('Qual foi a sua nota a está prova? '))

if ((media >= 7 and media < 10) or (prova >= 5 and prova <= 10)):
    print('Parabéns, você foi aprovado!')
elif (media > 10 or prova > 10):
    print('Digite uma nota entre 0 a 10')
else:
    print('Você foi reprovado')

# Atividade 2

senha_padrao = 1219
senha_tentativa = 0
while senha_tentativa != senha_padrao:
    senha_tentativa = int(input('Insira sua senha padrão: '))
    login_senha = senha_tentativa == senha_padrao
    if (login_senha == True):
        print(f'Login realizado com sucesso!')
    else:
        print('Senha incorreta, tente novamente!')