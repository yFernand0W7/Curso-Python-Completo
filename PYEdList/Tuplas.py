# Tuplas

doces = tuple(('chocolate', 'bom bom', 'paçoca'))
print(doces)
print(type(doces))

doces1 = ('chocolate', 'bom bom', 'paçoca')
print(doces1)
print(type(doces1))

num = (1, 2, 3, 4, 5, 6, 7, 8)
sub_tupla = num[2:4]
print(sub_tupla)
print(4 in num)

tupla = (6, 7, 8, 9, 10, 6, 6)
print(tupla.count(7))

print(' ---------------------------------- ')

tupla1 = (5, '3', True, 7234)
pos = tupla1.index('3')
print(pos)
print(type(tupla1))

print(' ---------------------------------- ')

tupla1 = (5, '3', True, 7234)
for x in tupla1:
    print(x)

print(' ---------------------------------- ')

tupla1 = (5, '3', True, 7234)
i = 0
while(i < len(tupla1)):
    print(tupla1[i])
    i += 1

print(' ---------------------------------- ')

numeros_set = (1, 2, 3)
numeros_lista = list(numeros_set)
numeros_lista[0] = 12
numeros_lista.append('Fim')
numeros_set = tuple(numeros_lista)
print(numeros_set)