# Type e Casting

texto = 'S'
numero = 2
decimal = 1.5
booleano = True
print(type(texto))
print(type(numero))
print(type(decimal))
print(type(booleano))

texto1 = '2'
texto2 = '1.5'
numero1 = int(texto1)
numero2 = float(texto2)
soma = numero1 + numero2
print(soma)

num = 21.45656
inteira = int(num)
print(f'A parte inteira do número {num} é {inteira}')

texto = 'O número é '
numero = 10.3
numero_texto = str(numero)
print(f'O número é {numero_texto}' )
print(type(numero_texto))

numero = 12345
texto = str(numero)
numero_de_digitos = len(texto)
print(f'O número {numero} tem {numero_de_digitos} dígitos')

vazio = None
numero_um = 15
numero_zero = 0
texto = 'Texto'
texto_vazio = ''
decimal_zero = 0.0
decimal = 3.5

print('Variável tem valor: ', bool(vazio))
print('Variável tem valor: ', bool(numero_um))
print('Variável tem valor: ', bool(numero_zero))
print('Variável tem valor: ', bool(texto))
print('Variável tem valor: ', bool(texto_vazio))
print('Variável tem valor: ', bool(decimal_zero))
print('Variável tem valor: ', bool(decimal))

# Atividade

saldo_banco = ''
saldo_banco = (str(input('Digite o seu saldo do banco ')))
saldo_banco = int(saldo_banco)
saldo_banco = saldo_banco - 1000
print(f'O seu saldo com desconto de R$ 1000 é R$ {saldo_banco}')