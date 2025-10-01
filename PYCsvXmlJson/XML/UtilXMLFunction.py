import xml.etree.ElementTree as xml
import os

def criaTagPessoa(nome, cpf, sexo, endereco):
  no_pessoa = xml.Element("Pessoa", attrib={'Nome':nome})
  no_cpf = xml.SubElement(no_pessoa, 'CPF')
  no_cpf.text = cpf

  no_sexo = xml.SubElement(no_pessoa, 'Sexo')
  no_sexo.text = sexo

  no_endereco = xml.SubElement(no_pessoa, 'Endereco')
  no_endereco.text = endereco

  return no_pessoa

raiz = xml.Element("DadosPessoais")
pessoa1 = criaTagPessoa("Rodrigo","1234545","Masculino","Rua abc")
pessoa2 = criaTagPessoa("Maria","432324","Feminino","Rua 123")
pessoa3 = criaTagPessoa("Ana","565677","Feminino","Rua 456")

raiz.append(pessoa1)
raiz.append(pessoa2)
raiz.append(pessoa3)

arvore = xml.ElementTree(raiz)

with open('dados_exemplo2.xml','wb') as files:
  arvore.write(files)

import xml.etree.ElementTree as xml
import os

def criaTagPessoa(nome, cpf, sexo, endereco):
  no_pessoa = xml.Element("Pessoa", attrib={'Nome':nome})
  no_cpf = xml.SubElement(no_pessoa, 'CPF')
  no_cpf.text = cpf

  no_sexo = xml.SubElement(no_pessoa, 'Sexo')
  no_sexo.text = sexo

  no_endereco = xml.SubElement(no_pessoa, 'Endereco')
  no_endereco.text = endereco

  return no_pessoa

dados = {
    'Rodrigo' : {
        'CPF': '123456788',
        'Sexo': 'Masculino',
        'Endereco':'Casa 345',
        'Idade': 23
    },
    'Fernando': {
        'CPF': '4545454',
        'Sexo': 'Masculino',
        'Endereco':'Rua y',
        'Idade': 23,
        'Filhos': ["Rodrigo","lucas"]
    },
       'Ana' : {
        'CPF': 'dafdfadf',
        'Sexo': 'Feminino',
        'Endereco':'Casa 345',
        'Idade': 28
    }
}

raiz = xml.Element("DadosPessoais")

for key in dados:
  nome = key
  dados_pessoa = dados[nome]
  cpf = dados_pessoa['CPF']
  sexo = dados_pessoa['Sexo']
  endereco = dados_pessoa['Endereco']
  #idade = dados_pessoa['Idade']
  pessoa = criaTagPessoa(nome, cpf, sexo, endereco)
  if 'Filhos' in dados_pessoa:
    filhos = xml.SubElement(pessoa,'Filhos')
    for filho in dados_pessoa['Filhos']:
      pessoa_filho = xml.SubElement(filhos, 'Pessoa', attrib={'nome': filho})
  raiz.append(pessoa)

arvore = xml.ElementTree(raiz)
with open('dados_pessoais_3.xml','wb') as files:
  arvore.write(files)

import xml.etree.ElementTree as xml
tree = xml.parse("dados_pessoais_3.xml")
root = tree.getroot()
print(root.tag)
for pessoa in root:
  print('  ', pessoa.tag, pessoa.attrib['Nome'])
  for dado in pessoa:
    if (dado.tag == 'Filhos'):
      for filho in dado:
        print('   ', filho.tag, filho.attrib['nome'])
    else:
      print('   ', dado.tag, dado.text)

import xml.etree.ElementTree as xml
import os

class Carro:
  def __init__(self, nome, potencia):
    self.nome = nome
    self.potencia = potencia
  
  @staticmethod
  def salva_carros(*carros):
    raiz = xml.Element("Raiz")

    for carro in carros:
      no_carro = xml.Element('Carro')
      no_nome = xml.SubElement(no_carro, 'Nome')
      no_nome.text = carro.nome

      no_potencia = xml.SubElement(no_carro, 'Potencia')
      no_potencia.text = str(carro.potencia)

      raiz.append(no_carro)
    arvore = xml.ElementTree(raiz)
    with open('carros_exemplo.xml','wb') as files:
      arvore.write(files)

  @staticmethod
  def le_carros():
    lista =[]
    tree = xml.parse('carros_exemplo.xml')
    root = tree.getroot()
    for carro in root:
      nome = None
      potencia = None

      for dado in carro:
        if (dado.tag == 'Nome'):
          nome = dado.text
        if (dado.tag == 'Potencia'):
          potencia = dado.text
      carro = Carro(nome, potencia)
      lista.append(carro)
    return lista

carro1 = Carro('Maverik',330)
carro2 = Carro('Nivus',200)
carro3 = Carro('Monza',180)

Carro.salva_carros(carro1,carro2,carro3)

lista_carros = Carro.le_carros()

for carro in lista_carros:
  print(carro.nome, carro.potencia)