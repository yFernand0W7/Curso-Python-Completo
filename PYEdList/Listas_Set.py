lista_set = {1, 2, 3}
print(lista_set)

lista_set.add(5)
print(lista_set)

lista_set.remove(1)
print(lista_set)

# Não deixa adicionar valores já na "Lista"

lista_set.clear()
print(lista_set)

lista_set = {1, 2, 3}
print(len(lista_set))

lista_set = {1, 2, 3}
print(1 in lista_set)

lista_set = {1, 2, 3, '4', True, 6.1}
for item in lista_set:
    print(item)

# True = 1 e False = 0

set1 = {1, 2, 3}
set2 = {1, 2, 3, 4}
set_unido = set1.union(set2)
print(set_unido)

set1 = {1, 2, 3}
set2 = {1, 2, 3, 4}
set_unido = set1.intersection(set2)
print(set_unido)

set1 = {1, 2, 3}
set2 = {1, 2, 3, 4}
set_dif = set2.difference(set1)
print(set_dif)