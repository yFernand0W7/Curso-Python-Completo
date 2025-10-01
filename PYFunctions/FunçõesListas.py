lista = [5, 10, 2, 1, 5, 10]
lista_ord = sorted(lista)
print(lista_ord)

lista1 = ['a', 'b', 'x', 'ab', 'd', 'c']
lista_ord1 = sorted(lista1)
print(lista_ord1)

lista = [5, 10, 2, 1, 5, 10]
lista_ord = sorted(lista)
print(lista_ord)

def sort_por_tamanho(item):
    return len(item)

lista = ['a', 'b', 'ab', 'de', 'abc', 'abcd']
print(sorted(lista, key = sort_por_tamanho))

lista = [5, 10, 2, 1, 5, 10]
lista.reverse()
print(lista)

produtos = [['carro', 'R$ 100.000'],
            ['cadeira', 'R$ 1000'],
            ['Moto', 'R$ 40000'],
            ['geladeira', 'R$ 20000'],
            ['armário', 'R$ 1500']]

for produto, valor in produtos:
    print(produto, valor)


nomes = ('José', 'Carlos', 'João')
dicionario = dict.fromkeys(nomes, 10)
print(dicionario)