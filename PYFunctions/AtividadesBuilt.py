# Att

def subtracao(num1, num2):
    return abs(num1 - num2)

print(subtracao(-200, -100))

# Formula de Bhaskara

import math
from math import sqrt

print('Você está prestes a realizar a operação de Bhaskara: ')
a = int(input('Digite o coeficiente "a": '))
b = int(input('Digite o coeficiente "b": '))
c = int(input('Digite o coeficiente "c": '))

delta = ((b**2) - (4*a*c))
print(f"Delta calculado: {delta}")

if delta == 0:
    print('Delta é igual a 0, assim terá somente uma raiz')
    x = -b / (2*a)
    print(f'A operação possui uma única raiz real: {x}')
elif delta > 0:
    print('Delta é maior que 0, assim terá duas raízes')
    x1 = (-b + sqrt(delta)) / (2*a)
    x2 = (-b - sqrt(delta)) / (2*a)
    print(f'A operação possui duas raízes reais: {x1} e {x2}')
else:
    print('Delta menor que zero, valor não existe nos reais - Logo não há solução real')