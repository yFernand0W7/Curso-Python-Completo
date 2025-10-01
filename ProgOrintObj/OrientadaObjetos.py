class Teste:
    pass

minha_classe = Teste()
print(type(minha_classe))

print(' ============================================= ')

class NossaClasse:
    def __init__(self):
        print('Eu existo')

var = NossaClasse()
print(type(var))

print(' ============================================= ')

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        print(f'Pessoa com nome {nome} e idade {idade} criada')

pessoa1 = Pessoa('Rodrigo', 34)
pessoa2 = Pessoa('Lucas', 21)

print(pessoa1.nome)
print(pessoa2.idade)

print(' ============================================= ')

class Pessoa:
    especie = 'Homo Sapiens'
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        print(f'Pessoa com nome {nome} e idade {idade} criada')

pessoa1 = Pessoa('Rodrigo', 34)
pessoa2 = Pessoa('Lucas', 21)

print(pessoa1.nome)
print(pessoa2.idade)

print(pessoa1.especie)
print(pessoa2.especie)

print(' ============================================= ')

class Pessoa:
    especie = 'Homo Sapiens'
    num_pessoa = 0
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade 
        Pessoa.num_pessoa += 1


pessoa1 = Pessoa('Rodrigo', 34)
pessoa2 = Pessoa('Lucas', 21)
pessoa3 = Pessoa('Maria', 11)

print(Pessoa.num_pessoa)

print(' ============================================= ')

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
    def print_nome(self):
        print(F'Meu nome é {self.nome}')

pessoa1 = Pessoa('Rodrigo', 34)
pessoa2 = Pessoa('Maria', 22)

pessoa1.print_nome()
pessoa2.print_nome()

print(' ============================================= ')

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def print_string(self, nome):
        print(f'Meu nome é {nome}')

    def print_nome(self):
        self.print_string(self.nome)

pessoa1 = Pessoa('Rodrigo', 34)
pessoa2 = Pessoa('Maria', 22)

pessoa1.print_nome()
pessoa2.print_nome()

print(' ============================================= ')

class Pessoa:
    def __init__(self, nome):
        self.nome = nome
    def insere_idade(self, idade):
        self.idade = idade

rodrigo = Pessoa('Rodrigo')
rodrigo.insere_idade(34)

print(rodrigo.idade)

print(' ============================================= ')

# Classes com uma Classe como Atributo

class Tipo1:
    def __init__(self, outra_classe):
        self.outra = outra_classe

class Tipo2:
    numero = 10

classe2 = Tipo2()
classe1 = Tipo1(classe2)

print(classe1.outra.numero)

print(' ============================================= ')

class Exemplo:
    def __init__(self):
        pass

lista = []
ex1 = Exemplo
ex2 = Exemplo

lista.append(ex1)
lista.append(ex2)

print(lista[1])

print(' ============================================= ')

class FormaGeometrica:
    def __init__(self, altura, largura):
        self.altura = altura
        self.largura = largura

class Quadrado(FormaGeometrica):
    pass

class Triangulo(FormaGeometrica):
    pass

quadrado = Quadrado(100, 50)
triangulo = Triangulo(100, 50)