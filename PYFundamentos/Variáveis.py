# Variáveis

_numero = 1
Numero = 2
numero = 3
numero123 = 4
print(_numero, Numero, numero, numero123)

numero = 10
print(numero)
numero = 20
print(numero)

texto = 'Olá Mundo!'
print(texto)

# Tipos Primitivos

variavel = None
print(variavel)

inteiro = 10
print(inteiro)

decimal = 1.53
print(decimal)

texto = 'olá, isto é um texto'
print(texto)

var = True
print(var)
var = False
print(var)

var1 = 10
var2 = var1
print(var2)

# Demonstração que variaável sofre alterações constantes de carga
print(' ------------------------------------- ')
var = None
print(var)
var = 1
print(var)
var = 'Texto'
print(var)

print(' ------------------------------------- ')

saldoBancario = 100
SaldoBancario = 100
saldo_bancario = 100 # Padrão Snake Case

print(' --------------------------------------')
# Crie variáveis que guarde seu nome, CPF e uma que indique se você esta casadom em seguida printe esses valores
nome = 'Fernando Perinotto'
cpf = 39695363830
Casado = (input('Você é casado? Sim ou Não '))
if(Casado == 'Sim'):
    Casado = 'Sim, estou casado'
else:
    Casado = ('Não, não está casado')

print(f'Meu nome é {nome}')
print(f'Meu CPF é {cpf}')
print(f'Estou casado? {Casado}')