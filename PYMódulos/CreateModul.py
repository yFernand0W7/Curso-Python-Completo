import teste

print(teste.PI)
var = teste.Teste()

teste.MyFunc(10)

print(' ======================================= ')

from teste import PI

print(PI)

from teste import MyFunc

MyFunc(9)

print(' ======================================= ')

print(__name__)
print(teste.__name__)
print(teste.__file__)

def main():
    print('Aqui inicia o programa')

if (__name__ == '__main__'):
    main()

import sys
if (__name__ == '__main__'):
    print('Número de argumentos é: ', len(sys.argv))
    print('Argumentos são ', sys.argv)

if (__name__ == '__main__'):
    exit(0)

print(sys.__doc__)