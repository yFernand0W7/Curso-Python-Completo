lista = [1, 10, 6, 7, 8, 10]
soma = 0

for i in lista:
    soma += i
print(soma)

print(' ===================================== ')

lista = [x for x in range(1, 101)]
print(lista)

print(' ===================================== ')

lista1 = [30, 4, 43, 52, 65, -10]
lista2 = [43, 2, 76, 2, 32, 65, 3]

lista_unida = list(set(lista1) | set(lista2))
print(lista_unida)

print(' ===================================== ')

meses = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
mes_digitado = int(input('Digite o mês que você nasceu: (Número) '))
print(f'O mês que você nesceu é {meses[mes_digitado - 1 ]}')

print(' ===================================== ')


obj = {'teclado': 'digitar', 'lápis': 'escrever', 'roupa': 'vestir'}
obj_digitado = str(input('Qual objeto deseja visualizar: '))

if obj_digitado in obj:
    print(f'O objeto {obj_digitado} tem sua função de: {obj[obj_digitado]}')
else: 
    print('Objeto não encontrado!')

print(' ===================================== ')

lista = [x for x in range(4, 100) if x % 4 == 0]
print(lista)

print(' ===================================== ')

lista = [x for x in range(0, 110) if x % 10 == 0]
print(lista)