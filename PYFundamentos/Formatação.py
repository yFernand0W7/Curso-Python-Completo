# Formatação

# %s texto
# %d inteiro
# %f real

nome = 'Carolina'
texto_formatado = f'O nome dela é {nome}'
print(texto_formatado)

nome = 'Rodrigo'
idade = 23
altura = 1.73
text0 = f'Meu nome é {nome} tenho {idade} anos e tenho {altura} metros de altura'
print(text0)

numero_gigante = 1.232376463
print(f'Número gigante formatado: {numero_gigante}')

print(f"Número gigante formatado: {numero_gigante:.2f}")

# Printa até achar o primeiro 3
n = str(numero_gigante)
print(f'Número gigante formatado: {n[:n.find('3')+1]}')

valor = False
print(f'O valor é {valor}')

# Trazer somente valor inteiro
decimal = 23.4566
print(f'A parte inteira é {int(decimal)}')

# Formatação com Caracteres Especiais
texto = ('Olá, assim se quebra uma linha,\n\tentendeu?\n\t\tfim')
print(texto)

# Escreva e formate a data em que você nasceu
dia_nasc = 11
mes_nasc = 1
ano_nasc = 2005
print(f'Eu nasci em {dia_nasc}' + '/' + f'{mes_nasc}' + '/' + f'{ano_nasc}')

# Outra forma
dia_nasc = 11
mes_nasc = 1
ano_nasc = 2005
print(f'Eu nasci em {dia_nasc:02d}/{mes_nasc:02d}/{ano_nasc:02d}')

# Escreva e formate hora e minuto atual
hora = 21
minuto = 54

print(f'Agora são {hora} horas e {minuto} minutos')

# Escreva um programa que contêm o número PI, que deve ter o valor exato de 3.14159265359. Agora formate apenas 5 decimais
numero_pi = 3.14159265359
print(f'O PI é {numero_pi:.5f}')