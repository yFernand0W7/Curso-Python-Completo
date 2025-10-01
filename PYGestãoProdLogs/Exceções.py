print('Início')
lista = [1, 2, 3]
try:
    print(lista[10])
except Exception as error:
    print('Falha do acessar, linha não encontrada, mensagem: ', str(error))
print('Fim')

# Caso - print(lista[0]) - Código será copilado corretamente apresentando 'Fim'

print(' ============================================================ ')

print('Início')
lista = [1, 2, 3]
try:
    print(lista[10])
except:
    print('Falha do acessar, linha não encontrada')
finally:
    del lista
    print('Executa sempre que o try-exceot acabar, mesmo que não ocorra erro')
print('Fim')

print(' ============================================================ ')

print('Início')
lista = [1, 2, 3]
try:
    print(lista[10])
except:
    print('Falha do acessar, linha não encontrada')
else:
    print('Não houve erro')
print('Fim')

print(' ============================================================ ')

print('Início')
lista = [1, 2, 3]
try: # Código que pode dar erro
    print(lista[10])
except: # Código executado se der erro
    print('Falha do acessar, linha não encontrada')
else: # Código executado se der certo
    print('Não houve erro')
finally: # Código sempre a ser executado
    print('Sempre vai ser executado')
print('Fim')

print(' ============================================================ ')

print('Início')
lista = [1, 2, 3]
try:
    print(lista[10])
except IndexError as erro1:
    print('Erro de acesso ao índice: ', str(erro1))
except:
    print('Ocorreu outro erro')
else:
    print('Executa se não ocorreu erro')

print('Fim')

print(' ============================================================ ')

print('Início')
lista = [1, 2, 3]
numero = 0
try:
    divisao = 10 / numero
    print(lista[10])
except IndexError as erro1:
    print('Erro de acesso ao índice: ', str(erro1))
except ZeroDivisionError as error2:
    print('Erro de divisão por zero: ', str(error2))
except Exception as error3:
    print('Ocorreu outro erro: ', str(error3))
else:
    print('Executa se não ocorrer erro')

print('Fim')