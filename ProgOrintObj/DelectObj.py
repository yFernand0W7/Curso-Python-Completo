numero = 10
del numero
print(numero)

arr = [1,2,3]
del arr
print(arr)

arr = [1,2,3]
del arr[0]
print(arr)

class Teste:
  def __init__(self):
    pass

varivel = Teste()
## del variavel

class Teste:
  def __init__(self, num):
    self.num = num

variavel = Teste(10)
print(variavel.num)

del variavel.num

print(variavel.num)

class Teste:
  def __init__(self):
    self.lista = [1,2,3]
  def __del__(self):
    print("Fui deletado")

teste = Teste()
del teste

class Pessoa:
  def __init__(self, nome):
    self.__nome = nome

  def get_nome(self):
    print("pegando nome")
    return self.__nome
  
  def set_nome(self, nome):
    print("setando nome")
    self.__nome = nome

  def del_nome(self):
    print("deletando nome")
    del self.__nome

  nome = property(get_nome, set_nome, del_nome)

instancia = Pessoa("Larissa")

del instancia.nome

class Pessoa:
  def __init__(self, nome):
    self.__nome = nome
  
  @property
  def nome(self):
    return self
  
  @nome.deleter
  def nome(self):
    print("deletando nome")
    del self.__nome

instancia = Pessoa("Larissa")
del instancia.nome