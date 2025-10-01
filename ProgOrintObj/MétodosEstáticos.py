class Teste:
    def __init__(self, gasolina):
        pass
    @classmethod
    def class_method(cls):
        print(cls)
    @staticmethod
    def static_method():
        print('static method')

Teste.class_method()
Teste.static_method()

testando = Teste('aditivada')
testando.class_method()

print(' =========================== ')
print(' ============================')

class Veiculo:
    def __init__(self, nome, gasolina, potencia):
        self.nome = nome
        self.gasolina = gasolina
        self.potencia = potencia
    @classmethod
    def cria_carro(cls):
        return cls('carro', 'comum', 200)
    @classmethod
    def cria_trator(cls):
        return cls('trator', 'aditivada', 500)
    
veiculo1 = Veiculo.cria_carro()
veiculo2 = Veiculo.cria_trator()

print(veiculo1.nome)
print(veiculo1.gasolina)
print(veiculo1.potencia)

print(' =========================== ')
print(' ============================')

class Veiculo:
    __numero_veiculo = 0
    def __init__(self, nome, gasolina, potencia):
        self.nome = nome
        self.gasolina = gasolina
        self.potencia = potencia
        Veiculo.__numero_veiculo +=1
    @staticmethod
    def get_numero_carros():
        return Veiculo.__numero_veiculo
    
carro = Veiculo('carro', 'gasolina', 200)
carro2 = Veiculo('carro2', 'aditivada', 500)

print(Veiculo.get_numero_carros())