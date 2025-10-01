# Dicionários

dic = {'chave': 'valor'}
print(dic)
print(type(dic))

idades = {'ana': 10, 'maria': 20, 'joão': 34, 'fernando': 'indefinido'}
print(idades)

print(idades['maria'])
print(idades['fernando'])

idades.get('fernando')

idades = {'ana': 10, 'maria': 20, 'joão': 34, 'fernando': 'indefinido'}
idades['maria'] = 30
idades.update({'joão': 40})

print(idades)

idades = {'ana': 10, 'maria': 20, 'joão': 34, 'fernando': 'indefinido'}
idades['marcos'] = 90
idades.pop('ana')
print(idades)
idades.popitem()
print(idades)

# Continuação

idades = {'ana': 10, 'maria': 20, 'joão': 34, 'fernando': 'indefinido'}
lista = idades.items()
print(lista)
for item in lista:
    print(item[0], item[1])

print(' ----------- ')

idades = {'ana': 10, 'maria': 20, 'joão': 34, 'fernando': 'indefinido'}
chaves = idades.keys()
valores = idades.values()
for item in chaves:
    print(item)
print(' ----------- ')
for item in valores:
    print(item)

idades = {'ana': 10, 'maria': 20, 'joão': 34, 'fernando': 'indefinido'}
lista_nome = list(idades.values())
pessoas_com_20_anos = lista_nome.count(20)
print(f'Quantidade de pessoas com 20 anos é: {pessoas_com_20_anos}')

print(' ----------- ')

dados_maria = {'sexo': 'feminino',
               'cpf': '12345678910',
               'rg': '19487555'}

dados_joao = {'sexo': 'masculino',
              'cpf': '123864585423',
              'rg': '878787'}

dados_ana = {'sexo': 'feminino',
             'cpf': '1313141414114',
             'rg': '624252'}

dados_por_nome = {
    'ana': dados_ana,
    'maria': dados_maria,
    'joao': dados_joao
}

print(dados_por_nome)

print(dados_por_nome['joao']['sexo'])
print(dados_por_nome['ana']['cpf'])