# raise Exception('Nós geramos uma exceção!')

# raise IndexError('Exceção de índice!')

def printa_positivo(num1):
    if num1 < 0:
        raise ValueError('Valor não pode ser negativo')
    print(num1)

try:
    printa_positivo(-10)
except ValueError as error1:
    print('O erro é: ', str(error1))
except Exception as error2:
    print('Erro qualquer: ', str(error2))

lista = [1]
try:
    print(lista[10])
except IndexError as error:
    raise error