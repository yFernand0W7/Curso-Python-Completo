# Join de Iteradores

texto1 = 'olá'
print("#".join(texto1))

print(' ======================================== ')

lista = ['a', 'b', 'c', 'd']
letras = ' '.join(lista)
print(letras)

print(' ======================================== ')

letras = '-'.join([str(i) for i in range(10)])
print(letras)

print(' ======================================== ')

def anos():
    for i in range(2020, 2030):
        yield str(i)

letras = '-'.join(anos())
print(letras)

print(' ======================================== ')

lista = [1, 2, 3]
iterador = iter(lista)
print(next(iterador))
print(next(iterador))
print(next(iterador))
# print(next(iterador))


lista = [1, 2, 3]
iterador = iter(lista)

while(True):
    try:
        print(next(iterador))
    except:
        break