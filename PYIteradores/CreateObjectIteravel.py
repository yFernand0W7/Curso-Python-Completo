class ColecaoNumeros:
    def __init__(self, numero_max):
        self.max = numero_max
    def __iter__(self):
        self.numero_atual = 0
        return self
    
    def __next__(self):
        if self.numero_atual <= self.max:
            retorno = self.numero_atual
            self.numero_atual += 1
            return retorno
        else:
            raise StopIteration
        
colecao = ColecaoNumeros(6)

for item in colecao:
    print(item)

print(' ======================================== ')

def ancora():
    yield 1
    yield 2
    yield 3

for item in ancora():
    print(item)

print(' ======================================== ')

def meu_range(num):
    local_num = 0
    while local_num < num:
        yield local_num
        local_num += 1

for i in meu_range(10):
    print(i)

print(' ======================================== ')

# Enumerate

lista = ['a', 'b', 'c']

for item in enumerate(lista):
    print(item)

print(' ======================================== ')

lista = ['a', 'b', 'c']

for indice, valor in enumerate(lista):
    print(indice, valor)

print(' ======================================== ')

def anos():
    yield '2000'
    yield '2001'
    yield '2002'
    yield '2003'
    yield '2004'
    yield '2005'
    yield '2006'
    yield '2007'
    yield '2008'

for indice, valor in enumerate(anos()):
    print(indice, valor)

print(' ======================================== ')

for valor, indice in enumerate(range(0, 20, 5)):
    print(valor, indice)

print(' ======================================== ')

# Unpacking de Iteradores

produtos = [['carro', '200.000'],
            ['cadeira', '1000'],
            ['moto', '33000'],
            ['geladeira', '2000'],
            ['armário', '15000']
            ]

for produto, valor in produtos:
    print(produto, valor)

print(' ======================================== ')

def gen1():
    yield [1,2]
    yield [3,4]
    yield [5,6]

for x, y in gen1():
    print(x, y)