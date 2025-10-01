# List Comprehensions

lista = [x for x in range(0, 11)]
print(lista)

lista1 = ['1', 'zero', 'Quatro']
lista1 = [x for x in lista1]
print(lista1)

lista2 = [x for x in range(0, 11) if x % 2 == 0]
print(lista2)

lista_aux = [1, 5, 9]
lista = [x for x in range(0, 11) if x not in lista_aux]
print(lista)

lista = [x for x in range (-10, 20) if x <= 10 if x >= 0]
print(lista)

lista = [x * 2 for x in range(0, 11)]
print(lista)

lista = [str(x) for x in range(0, 11)]
print(lista)

lista = ['Par' if x % 2 == 0 else 'Ímpar' for x in range(0, 11)]
print(lista)

lista = [str(x) + ' Par' if x % 2 == 0 else str(x) + ' Ímpar' for x in range(0, 11)]
print(lista)

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lista = list(filter(lambda x: x % 2 == 0, lista))
print(lista)

lista = [[str(x) + str(y) for x in range(1, 5)] for y in range(1, 5)]
print(lista)

lista = [[str(x) + '*' + str(y ) + '=' + str(x*y) for x in range(1, 5)] for y in range(1, 5)]
print(lista)

# Continuação

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9]
lista = list(filter(lambda x: x % 2 == 0, lista))
print(lista)

lista = [x for x in range(1, 5)]
print(lista)

lista = [[x for x in range(1, 5)] for y in range(1, 5)]
print(lista)

lista = [[str(x) + str(y) for x in range(1, 5)] for y in range(1, 5)]
print(lista)

lista = [[str(x) + '*' + str(y) + '=' + str(x*y) for x in range(1,11)] for y in range(1, 11)]
print(lista)