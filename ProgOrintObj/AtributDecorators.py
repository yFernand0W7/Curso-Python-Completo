class Natural:
    def __init__(self, numero):
        self.__numero = numero

    @property
    def numero(self):
        print('pegando numero')
        return self.__numero
    
    @numero.setter
    def numero(self, value):
        if value >= 0:
            self.__numero = value
            print('setando numero para ', value)

numero = Natural(10)
numero.numero = 20
print(numero.numero)

numero.numero = -10
print(numero.numero)

print(' ==================================== ')
print(' ==================================== ')

class Pessoa:
  def __init__(self, nome):
    self.__nome = nome
  @property
  def nome(self):
    return self.__nome.capitalize()
  @nome.setter
  def nome(self, value):
    if (len(value)!=0):
      self.__nome = value

pessoa = Pessoa("rodrigo")
print(pessoa.nome)
pessoa.nome = 'fernando'
print(pessoa.nome)
pessoa.nome = ''
print(pessoa.nome)