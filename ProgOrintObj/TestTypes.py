e_inteiro = isinstance(5, int)
print(e_inteiro)

e_inteiro = isinstance(5, (int, float, str))
print(e_inteiro)

e_inteiro = isinstance(5, (str))
print(e_inteiro)

print(' ===================================== ')
print(' ===================================== ')

class Base:
    def __init__(self):
        pass

classe = Base()
e_base = isinstance(classe, Base)
print(e_base)

class Herdeiro(Base):
    def __init__(self):
        super().__init__()
        pass

classe = Herdeiro()
e_base = isinstance(classe, Base)
e_herdeiro = isinstance(classe, Herdeiro)
print(e_base)
print(e_herdeiro)

e_base = issubclass(Base, Herdeiro)
e_herdeiro = issubclass(Herdeiro, Base)
print(e_base)
print(e_herdeiro)

print(' ===================================== ')
print(' ===================================== ')

def soma(num1, num2):
    if isinstance(num1, (int, float)) and isinstance(num2, (int, float)):
        return num1 + num2
    else:
        return None
    
print(soma(1,34.3))
print(soma(True, 'Texto'))

print(' ===================================== ')
print(' ===================================== ')

class Veiculo:
    def __init__(self):
        pass
    def acelera(self):
        pass

class Moto(Veiculo):
    def __init__(self):
        super().__init__()
        pass

class Carro(Veiculo):
    def __init__(self):
        super().__init__()
        pass
    def re(self):
        print('Dando ré')

def faz_re(var):
    if isinstance(var, Carro):
        var.re()
    else:
        return
    
motinho = Moto()
carrinho = Carro()

faz_re(motinho)
faz_re(carrinho)

print(' ===================================== ')
print(' ===================================== ')

# Uso de With

class Lista():
    def __init__(self):
        pass

    def __enter__(self):
        print('Memória Iniciada')
        self.lista = [i for i in range(0, 11)]
        return self.lista
    
    def __exit__(self, *args, **kwargs):
        print('Memória Liberada')
        del self.lista

with Lista() as temp_lista:
    for i in temp_lista:
        print(i)
    
print('Aqui o objeto já não existe mais!')

print(' ===================================== ')
print(' ===================================== ')

class MeuNumero:
    def __init__(self, numero):
        self.numero = numero
    def __add__(self, outro):
        return self.numero + outro.numero
    
num1 = MeuNumero(10)
num2 = MeuNumero(20.5)

print(num1 + num2)

print(' ===================================== ')
print(' ===================================== ')