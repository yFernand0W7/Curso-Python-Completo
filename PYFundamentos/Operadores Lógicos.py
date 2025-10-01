# Operadores Lógicos

resultado1 = True and False
print(resultado1)

resultado2 = True and True
print(resultado2)

var1 = True
var2 = True
var3 = False
resultado3 = (var1 and var2 and var3)
print(resultado3)

clima_bom = True
estou_disposto = True
vou_ao_mercado = clima_bom and estou_disposto
print(f'Vou ao mercado? {vou_ao_mercado}')

resultado = True or True
print(resultado)

resultado = False or False
print(resultado)

sei_programar = True
sei_investir = True
ganho_bom_salario = sei_programar or sei_investir
print(f'Terei um bom salário? {ganho_bom_salario}')

resultado = True
print(not resultado)

porta_aberta = True
tem_chave = False
print('Estou trancado? ', not porta_aberta and not tem_chave)

vai_chover = 'T'

while vai_chover != True and vai_chover != False:
    print("Vai chover hoje? (Digite 'S' ou 'N')")
    vai_chover = str(input())
    if vai_chover == 'S':
        vai_chover = True
    elif vai_chover == 'N':
        vai_chover = False
    else:
        print("Por favor, insira o caractere 'S' ou 'N'")

tem_prova = 'T'

while tem_prova != True and tem_prova != False:
    print("Tem prova hoje? (Digite 'S' ou 'N')")
    tem_prova = str(input())
    if tem_prova == 'S':
        tem_prova = True
    elif tem_prova == 'N':
        tem_prova = False
    else:
        print("Por favor, insira o caractere 'S' ou 'N'")

if vai_chover == True and tem_prova == True:
    print('Hoje eu preciso ir para aula!')
elif vai_chover == False and tem_prova == True:
    print('Hoje eu preciso ir para aula!')
else:
    print('Hoje eu não preciso ir para aula!')

# Atividade

faltar_comida = 'T'

while faltar_comida != True and faltar_comida != False:
    print("Vai faltar comida? (Digite 'S' ou 'N')")
    faltar_comida = str(input())
    if faltar_comida == 'S':
        faltar_comida = True
    elif faltar_comida == 'N':
        faltar_comida = False
    else:
        print("Por favor, insira o caractere 'S' ou 'N'")

dia_sabado = 'T'

while dia_sabado != True and dia_sabado != False:
    print("Hoje é Sexta-feira? (Digite 'S' ou 'N')")
    dia_sabado = str(input())
    if dia_sabado == 'S':
        dia_sabado = True
    elif dia_sabado == 'N':
        dia_sabado = False
    else:
        print("Por favor, insira o caractere 'S' ou 'N'")

if faltar_comida == True and dia_sabado == True:
    print('Você precisa ir ao mercado!')
elif faltar_comida == False and dia_sabado == True:
    print('Você precisa ir ao mercado!')
else:
    print('Você não precisa ir mercado!')