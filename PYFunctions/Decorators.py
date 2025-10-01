# Decorators

def DeixaMaisculo(func):
    def inner_func():
        return func().upper()
    return inner_func

@DeixaMaisculo
def retorna_string():
    return 'string de teste'

valor = retorna_string()
print(valor)

print(' ------------------------------------- ')

def DeixaMaisculo(func):
    def inner_func(str1, str2):
        return func(str1, str2).upper()
    return inner_func

@DeixaMaisculo
def concatena_strings(str1, str2):
    return str1 + str2

valor = concatena_strings('Teste', 'abc')
print(valor)

print(' ------------------------------------- ')

def DeixaMaisculo(func):
    def inner_func(texto):
        return func(texto).upper()
    return inner_func

def InsereParenteses(func):
    def inner_func(texto):
        return '(' + func(texto) + ')'
    return inner_func

@DeixaMaisculo
@InsereParenteses
def formata_str(texto):
    return texto

print(formata_str('Esse texto será formatado'))

print(' ------------------------------------- ')
print(' Atividades ')

def e_negativo(num1):
    if (num1 >= 0):
        return True
    else:
        return False
    
print(e_negativo(0))
print(e_negativo(-1))

print(' ------------------------------------- ')

def ultima_str(texto):
    return texto[-1]

print(ultima_str('Teste'))

print(' ------------------------------------- ')