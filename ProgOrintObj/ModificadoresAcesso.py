class Segredo:
    def __init__(self):
        self.__segredo = 'Senha123'

seg = Segredo()
## print(seg.__segredo)

print(' ==================================== ')
print(' ==================================== ')

class Segredo:
    def __init__(self):
        self.__segredo = 'Senha123'

    def __printa_segredo(self):
        print(self.__segredo)

    def printa_segredo(self):
        self.__printa_segredo()

seg = Segredo()
seg.printa_segredo()

print(' ==================================== ')
print(' ==================================== ')

class Base:
    def __base__privada(self):
        print('Pertenco a somente a base')
    def _baseprotegida(self):
        print('Pertenco a Base e a quem me herdar')

class Filha(Base):
    def acessa_protegida(self):
        self._baseprotegida()

filha = Filha()
filha.acessa_protegida()

print(' ==================================== ')
print(' ==================================== ')

class Veiculo:
    def __init__(self):
        self.__marcha = 1
    def aumenta_marcha(self):
        self.__marcha += 1
        self.__marcha = min(self.__marcha,5)
    def diminui_marcha(self):
        self.__marcha -=1
        self.__marcha = max(self.__marcha,1)
    def marcha_atual(self):
        return self.__marcha
    
carro = Veiculo()
carro.aumenta_marcha()
print(carro.marcha_atual())
carro.diminui_marcha()
print(carro.marcha_atual())