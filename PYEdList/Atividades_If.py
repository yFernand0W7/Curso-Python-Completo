saldo_banco = -1500

salario = int(input('Digite seu salário a cair na conta: '))
saldo_banco += salario
if (saldo_banco >= 0):
    print(f'Seu saldo é de {saldo_banco}, sendo assim positivo.')
else:
    print(f'Seu saldo é de {saldo_banco}, sendo assim negativo.')

# -------------------------------------------------------------------------#

registro_cpf = 39695363830
senha_padrao = 1105
senha_usuario = 0

while senha_usuario != senha_padrao:
    senha_usuario = int(input('Digite a senha padrão para ser apresentado o CPF: '))
    if senha_usuario == senha_padrao:
        print(f'O CPF é: {registro_cpf}')
    else:
        print('Senha incorreta, tente novamente.')

# -------------------------------------------------------------------------#

idade_usuario = 0

while idade_usuario <= 0:
    idade_usuario = int(input('Digite sua idade: '))
    if (idade_usuario > 0 and idade_usuario <= 3):
        print('Você é um bebê')
    elif (idade_usuario > 3 and idade_usuario <= 13):
        print('Você é uma criança')
    elif (idade_usuario >= 18 and idade_usuario <= 65):
        print('Você é um adulto')
    elif (idade_usuario > 65):
        print('Você é um idoso')
    else:
        print('Digite uma idade maior que 0')