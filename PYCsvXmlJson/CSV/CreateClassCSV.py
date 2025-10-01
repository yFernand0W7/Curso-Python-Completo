# Acompanhamento do arquivo FileCSV.py
# CriandoClassePessoaPersistindoCSV
import csv

class Pessoa:
    def __init__(self, id, nome, profissao, altura):
        self.id = id
        self.nome = nome
        self.profissao = profissao
        self.altura = altura


    @staticmethod
    def le_pessoas():
        pessoas = []
        with open('pessoas.csv', 'r') as arquivo:
            leitor = csv.reader(arquivo, delimiter=',')
            for linha in leitor:
                pessoa = Pessoa(linha[0], linha[1], linha[2], linha[3])
                pessoas.append(pessoa)
        return pessoas
    
    @staticmethod
    def salva_pessoas(*pessoas):
        with open('pessoas.csv', 'a', newline='', encoding='utf-8') as arquivo:
            escritorCsv = csv.writer(arquivo, delimiter=',')
            for pessoa in pessoas:
                escritorCsv.writerow([pessoa.id, pessoa.nome, pessoa.profissao, pessoa.altura])

pessoa1 = Pessoa(23, 'José', 'Engenheiro', 1.65)
pessoa2 = Pessoa(12, 'Maria', 'Arquiteta', 1.50)
pessoa3 = Pessoa(44, 'Ana', 'Engenheiro', 1.71)

Pessoa.salva_pessoas(pessoa1, pessoa2, pessoa3)

lista_pessoa = Pessoa.le_pessoas()
for pessoa in lista_pessoa:
    print(pessoa.id, pessoa.nome, pessoa.profissao)