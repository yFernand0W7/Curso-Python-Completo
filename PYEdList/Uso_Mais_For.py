# Continuação Uso_For

texto = 'Olá, eu sou iterável'
for x in texto:
    print(x)

for x in range(0, 3):
    for y in range(0, 5):
        print(x, y)

for x in range(1, 4):
    print('-------------')
    for y in range(1, 11):
        print(f'{x} x {y} = {x * y}')

# =====================================
# Atividade

texto = str(input('Digite uma frase: '))
soma_caracteres = 0

for i in texto:
    if (i == " "):
        soma_caracteres += 0
    else:
        soma_caracteres += 1
print(f'{soma_caracteres}')

# =====================================
# Atividade

numero = int(input('Fatorial: '))
fatorial = 1

for i in range(1, numero + 1):
    fatorial *= i

print(f'O fatorial de {numero} é: {fatorial}')

# =====================================
# Atividade

for numero in range (3, 31):
    e_primo = True

    for num_teste in range(2, numero):
        if (numero % num_teste == 0):
            e_primo = False
            break

    if (e_primo):
        print(f'O número {numero} é primo')
    else:
        print(f'O número {numero} não é primo')