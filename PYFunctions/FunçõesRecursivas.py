# Funções Recursivas

def print_num(num):
    print(num)
    if num >= 10:
        return
    print_num(num + 1)

print_num(0)

print(' ---------------------------------- ')

def print_str(texto, indice):
    if indice == len(texto):
        return
    print(texto[indice])
    print_str(texto, indice + 1)

print_str('Python', 0)

print(' ---------------------------------- ')

def fatorial(num):
    if(num == 1 ):
        return 1
    return num * fatorial(num - 1)

print(fatorial(4))

# Funções Aninhadas

print(' ---------------------------------- ')

def pai():
    def filho():
        print('sou filho')
    filho()
pai()

print(' ---------------------------------- ')

def calculadora(num1, num2, op):
    def soma(a, b):
        return a + b
    def sub(a, b):
        return a - b
    def mult(a, b):
        return a * b
    def div(a, b):
        if (b != 0):
            return a / b
        else:
            print('Operação inválida!')
    if (op == '+'):
        return soma(num1, num2)
    elif(op == '-'):
        return sub(num1, num2)
    elif(op == '*'):
         return mult(num1, num2)
    elif(op == '/'):
        return div(num1, num2)

print(calculadora(2, 2, '/'))

print(' ---------------------------------- ')

def pega_func_print():
    def print_var(var):
        print(var)
    return print_var

print_me = pega_func_print()

print_me(10)
print(type(print_me))

print(' ---------------------------------- ')