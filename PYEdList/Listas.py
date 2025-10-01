array = []
array = list()

array_numeros = [1, 2, 3]
array_floats = [55.3, -22.1, 0.5]
array_str = ["A", "B", "C"]
array_misto = [1, 2, 3, "A", "B", "C"]
print(array_numeros)
print(array_floats)
print(array_str)
print(array_misto)

array = [1, 2, 3]
print(array)
primeiro_elemento = array[0]
print(primeiro_elemento)
array[0] = 20
print(array)

array = [1, 'Texto', 3]
print(array[1:3])

array = [1, 3, 4]
print(array)
array.append(2)
print(array)

array.insert(2, 99)
print(array)

array = [10, 2, 3, 20, '3']
array.remove(10)
print(array)
array.pop(2)
print(array)

print(len(array))

array.clear()
print(array)
print(type(array))

lista = [5, 6, 7, 2, 3, 4, 7]
teste = lista.count(7)
print(teste)

lista = [5, 6, 7, 2, 3, 4, 7]
testeindex = lista.index(7)
print(testeindex)

array1 = [1, 2, 3]
array2 = [4, 5, 6]
soma = array1 + array2
print(soma)

mult = array1 * 3
print(mult)


cores = ['azul', 'preto', 'amarelo']
for x in cores:
    print(x)

print(' ========================================= ')

cores = ['azul', 'preto', 'amarelo']
for i in range(0, len(cores)):
    print(cores[i])

print(' ========================================= ')

cores = ['azul', 'preto', 'amarelo']
indicador = 0

while (indicador < len(cores)):
    print(cores[indicador])
    indicador += 1

lista = [[1, 2, 3], [4, 5, 6]]
primeira_lista = lista[0]
segunda_lista = lista[1]
print(primeira_lista)
print(segunda_lista)
print(type(lista))

primeiro_elemento_primeira_lista = lista[0][0]
print(primeiro_elemento_primeira_lista)