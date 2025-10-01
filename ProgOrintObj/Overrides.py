class ClassPai:
    def __init__(self):
        print('Sou a classe pai')
    
class ClassFilha1(ClassPai):
    def __init__(self):
        print('Sou a classe filha 1')

class ClassFilha2(ClassPai):
    def __init__(self):
        print('Sou a classe filha 2')

pai = ClassPai()
filha1 = ClassFilha1()
filha2 = ClassFilha2()

print(' ==================================== ')
print(' ==================================== ')

class FormaGeometrica:
    def __init__(self, altura, largura):
        self.altura = altura
        self.largura = largura

class Quadrado(FormaGeometrica):
    def __init__(self, altura, largura, atributo_quadrado):
        super().__init__(altura, largura)
        self.atributo_quadrado = atributo_quadrado

class Triangulo(FormaGeometrica):
    def __init__(self, altura, largura, atributo_triangulo):
        super().__init__(altura, largura)
        self.atributo_triangulo = atributo_triangulo

quadrado = Quadrado(100, 200, 'quadrado')
triangulo = Triangulo(100, 200, 'triangulo')

print(quadrado.altura)
print(quadrado.atributo_quadrado)

print(triangulo.largura)
print(triangulo.atributo_triangulo)

print(' ==================================== ')
print(' ==================================== ')

class FormaGeometrica:
    def __init__(self, altura, largura):
        self.altura = altura
        self.largura = largura
    def calcula_area(self):
        pass

class Quadrado(FormaGeometrica):
    def calcula_area(self):
        return self.altura * self.largura
    
class Triangulo(FormaGeometrica):
    def calcula_area(self):
        return (self.altura * self.largura) / 2
    
quadrado = Quadrado(200, 200)
triangulo = Triangulo(200, 200)

print(quadrado.calcula_area())
print(triangulo.calcula_area())

print(' ==================================== ')
print(' ==================================== ')

class Veiculo:
    def __init__(self, marcha):
        self.marcha = marcha
    def aumenta_marcha(self):
        self.marcha += 1
        self.marcha = min(self.marcha,5)
    def diminui_marcha(self):
        self.marcha -= 1
        self.marcha = min(self.marcha,5)

class Palio(Veiculo):
    def __init__(self, marcha):
        super().__init__(marcha)

class EcoSport(Veiculo):
    def __init__(self, marcha):
        super().__init__(marcha)
    def aumenta_marcha(self):
        self.marcha += 1
        self.marcha = min(self.marcha,6)

carro = Palio(1)
carro.aumenta_marcha()
print(carro.marcha)

carro = Palio(5)
carro.aumenta_marcha()
print(carro.marcha)

carro = Palio(5)
carro.diminui_marcha()
print(carro.marcha)

print(' ==================================== ')
print(' ==================================== ')

class Base1:
    def __init__(self, atributo1):
        self.atributo1 = atributo1
    def Base1_print(self):
        print('Base1')

class Base2:
    def __init__(self, atributo2):
        self.atributo2= atributo2
    def Base2_print(self):
        print('Base2')

class MinhaClasse(Base1, Base2):
    def __init__(self, atributo1, atributo2):
        Base1.__init__(self, atributo1)
        Base2.__init__(self, atributo2)
        self.atributo1 = 10
        self.atributo2 = 20

var = MinhaClasse(1, 2)
print(var.atributo1)
print(var.atributo2)
var.Base1_print()
var.Base2_print()

print(' ==================================== ')
print(' ==================================== ')