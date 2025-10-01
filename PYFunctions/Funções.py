# Funçoes

def func():
    num = 10
    print(f'Uma função: {num}')

func()
func()

def print_var(numero):
    print(numero)

print_var(100)

def par_impar(num):
    if (num % 2 == 0):
        print(f'O número {num} é par')
    else:
        print(f'O número {num} é ímpar')

par_impar(10)

def print_soma(x, y):
    print(f'A soma entre os números {x} e {y} é: {x + y}')

print_soma(5, 4)

def func(*args):
    print(type(args))
    print(f'Argumentos são: {args}')

func(1, 2, 3)
func()
func(1, 4.5, True, [6, 9])

def print_sub(num1, num2):
    print(num1 - num2)

print_sub(5, 1)  

def func(**args):
    print(type(args))
    print(args)
    print(args['Valor'])

func(Valor = '10', operacao = 'Soma', resultado = 10)

def printa(x):
    print(x)

def executa_func(func, x):
    func(x)

minha_funcao = printa
print(type(minha_funcao))

executa_func(minha_funcao, 10)

def subtrai(num1, num2):
    valor = num1 - num2
    return valor

subtracao = subtrai(10, 3)

print(subtracao)

def len_int(numero):
    numero_em_texto = str(numero)
    return len(numero_em_texto)

num1 = 10
num2 = 200

tamanho1 = len_int(num1)
tamanho2 = len_int(num2)

print(f'O número {num1} tem {tamanho1} dígitos')
print(f'O número {num2} tem {tamanho2} dígitos')

faz_soma = lambda x: x + 10
valor = faz_soma(2)
print(valor)

multiplica = lambda x, y: x * y
valor = multiplica(2, 10)
print(valor)

def multiplica(y):
    return lambda x : x * y

valor = multiplica(2)

resultado = valor(10)

print(resultado)