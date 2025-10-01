import random 
from random import randrange

num = randrange(2,100)

if (num % 2 == 0):
    print(f'O número {num} é Par')
else:
    print(f'O número {num} é Ímpar')

print(' ============================= ')

lista = []
for i in range(100):
    num = randrange(1, 101)
    lista.append(num)

soma = sum(lista)
print(soma)

print(' ============================= ')

import calc_python
from calc_python import soma, sub

print(dir(calc_python))
teste = soma(10, 5)
teste1 = sub(10, 5)

print(soma.__doc__)
print(sub.__doc__)

print(' ============================= ')

import meu_random

# gera 10 números entre 1 e 100
numeros = meu_random.get_random_lista(1, 100, 10)

print("Lista gerada:", numeros)
print("Soma da lista:", sum(numeros))