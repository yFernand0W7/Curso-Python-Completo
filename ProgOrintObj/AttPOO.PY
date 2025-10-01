class Veiculo():
    def __init__(self, nome, potencia, autonomia):
        self.nome = nome
        self.potencia = potencia
        self.autonomia = autonomia
    
carro1 = Veiculo('Tracker', 155, 200)
carro2 = Veiculo('Ferrari', 700, 75)

print('Potência do carro 1: ', carro1.autonomia)

print(' =========================== ')
print(' ============================')

class Veiculo():
    def __init__(self, peso, rodas, potencia):
        self.peso = peso
        self.rodas = rodas
        self.potencia = potencia
    
class Moto(Veiculo):
    pass

class Carro(Veiculo):
    pass

class Onibus(Veiculo):
    pass

moto = Moto(100, 2, 50)
carro = Carro(1000, 4, 140)
onibus = Onibus(10000, 6, 400)

print('Moto, peso:', moto.peso, ' Rodas:', moto.rodas, 'Potência:', moto.potencia)
print('Carro, peso: ', carro.peso, ' Rodas:', carro.rodas, 'Potência:', carro.potencia)
print('Ônibus, peso:', onibus.peso, ' Rodas:', onibus.rodas, 'Potência:', onibus.potencia)

print(' =========================== ')
print(' ============================')