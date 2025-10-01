# Operadores Aritméticos

print(10 + 10)

numero = 10 + 10.5
print(numero)

outro_numero = 30 + numero
print(outro_numero)

numero = 20 - 10
print(numero)

numero = 10 * 2
print(numero)

numero = 10 / 3
print(numero)

numero = 10 // 3
print(numero)

numero = 2 ** 4
print(numero)

numero = 4 % 3
print(numero)

nume1 = 10 * 2 + 1
print(nume1)

nume1 = 10 * (2 + 1)
print(nume1)

nume1 = 3 * 3 - 9
print(nume1)

nume1 = 3 * (3 - 9)
print(nume1)

nume1 = 20
nume2 = 40
nume3 = 60
resultado = nume1 + nume2 + nume3
print(resultado)

resultado = resultado * 2
print(resultado)

resultado += 2
print(resultado)

# Crie um programa com ano atual subtraía com seu ano de nascimento e descubra sua idade
ano_atual = 2025
ano_nasc = 2005

resultado_idade = ano_atual - ano_nasc
print(f'Você tem aproxidamento {resultado_idade} anos')

#Crie um programa que faça média aritmética entre três números
numero1 = 4
numero2 = 7
numero3 = 8

media = ((numero1 + numero2 + numero3) / 3)
print(f'A média aritmética entre esses três números é: {media:.2f}')

# Crie um programa que calcule o IMC - peso em KG dividido pela altura em metros quadrado
peso_imc = (int(input('Qual o seu peso em KG? ')))
altura_imc = (float(input('Digite sua altura em metros. ')))

calculo_imc = (peso_imc / (altura_imc ** 2))
print(f'O resultado do seu IMC é: {calculo_imc:.2f}')