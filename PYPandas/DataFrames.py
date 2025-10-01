import pandas as pd
import numpy as np
import csv

with open('pessoas.csv', 'w', newline='', encoding='utf-8') as arquivo:
    escritorCsv = csv.writer(arquivo,delimiter=',')
    escritorCsv.writerow(["Nome", "Idade", "Profissão", "Altura"])
    escritorCsv.writerow(["Fernando", 45, "Eng. de Dados", 1.80])
    escritorCsv.writerow(["Maria", 34, "Professora", 1.73])
    escritorCsv.writerow(["Rodrigo", 56, "Dev", 1.77])
    escritorCsv.writerow(["Irene", 71, "Tec. Informática", 1.69])

nomes = ['Roger', 'Lucas', 'Cristiano', 'Maria']
data_frame = pd.DataFrame(nomes)
print(data_frame,end='\n\n')

numeros = [['11', '12', '13', '14'],
           ['11', '12', '13', '14'],
           ['11', '12', '13', '14'],
           ['11', '12', '13', '14']]

print(numeros)
print(type(numeros),end='\n\n')

data_frame = pd.DataFrame(numeros)
print(data_frame,end='\n\n')

data_frame = pd.DataFrame(numeros, columns=['a', 'b', 'c', 'd'], index=['x', 'y', 'w', 'z'])
print(data_frame)

print(' ================================================ ')

dados = {'Nome': ['Roger', 'Cristiano', 'Diego', 'Carla'],
         'Idade': [45,34,56,21],
         'Profissão': ['Engenheiro', 'Desenvolvedor', 'Metalurgico', 'Médica']
         }

data_frame = pd.DataFrame(dados)
print(data_frame)

print(' ================================================ ')

dados = {'Idade': [45,34,56,21],
         'Profissão': ['Engenheiro', 'Desenvolvedor', 'Metalurgico', 'Médica']
         }

data_frame = pd.DataFrame(dados, index=['Roger', 'Cristiano', 'Diego', 'Carla'])
print(data_frame)

print(' ================================================ ')

data = pd.read_csv('pessoas.csv')
print(data,end='\n\n')

print(' ================================================ ')

data = pd.read_csv('pessoas.csv', index_col='Nome')
print(data)

print(' ================================================ ')

for indice, linha in data.iterrows():
    print(indice, linha[0], linha[1], linha[2])

print(' ================================================ ')

for coluna in data:
    print(coluna,end='\n\n')

print(' ================================================ ')

for coluna in data:
    print(data[coluna])

print(' ================================================ ')

print(data,end='\n\n')

print(data.loc['Fernando'],end='\n\n')

print(data.loc['Fernando'][0],end='\n\n')

print(data.loc['Fernando']['Idade'])

print(' ================================================ ')

print(data.iloc[1:3],end='\n\n')

print(' ================================================ ')

idade = data['Idade']
print(idade[2], end='\n\n')

print(' ================================================ ')

print(data[['Idade', 'Altura']])

print(' ================================================ ')

colunas = data.loc[:, 'Idade':'Profissão']
print(colunas,end='\n\n')

print(' ================================================ ')

mask = data['Idade'] < 50
print(mask,end='\n\n')

nova_dframe = data[mask]
print(nova_dframe)

print(' ================================================ ')

nova_dframe = data[(data['Idade'] > 40) & (data['Altura'] > 1.75)]
print(nova_dframe)

print(' ================================================ ')

# Atualização Valores

data.at['Fernando', 'Idade'] = 20
print(data,end='\n\n')

data.iat[2, 0] = 37
print(data,end='\n\n')

data.loc['Irene', 'Idade':'Profissão'] = (54, 'Professora')
print(data)

data.iloc[1, 0] = 23
print(data)

# Inserindo Linhas e Colunas
data_adicional = pd.DataFrame({'Idade':[34,21,54],
                               'Profissão':['Paraquedista', 'Professor', 'Cozinheiro'],
                               'Altura': [1.79, 1.76, 1.90]},
                               index=['Julia', 'Roberto', 'Jack']
                               )

data_adicional.index.name = 'Nomes'
print(data_adicional,end='\n\n')

print(' ================================================ ')

# Inserindo data_adicional em data

data = pd.concat([data, data_adicional])
print(data,end='\n\n')

print(' ================================================ ')

''' data = pd.read_csv('pessoas.csv', index_col='Nome')
data

data['Sobrenome'] = None
data

data['Sobrenome'] = ['Silva','Sagan','','','','']
data

data.insert(loc=1,column='Data Nascimento', value=['30/09/2000' for i in range(6)])
data

data = pd.read_csv('pessoas.csv', index_col='Nome')
data

data2 = data.drop(index = ['Roger','Diego'])
data2

data.drop(index = ['Roger','Diego'], inplace=True)
data

data.drop(index=data.index[[0,1]], inplace=False)

data

data = pd.read_csv('pessoas.csv', index_col='Nome')
data

data.drop(index=data[data['Altura']>= 1.7].index, inplace=True)
data

data = pd.read_csv('pessoas.csv', index_col='Nome')
data

data.drop(columns=['Idade'], inplace=True)
data

data.columns

data.drop(columns=data.columns[[0,1]], axis=1, inplace=True)
data

data = pd.read_csv('pessoas.csv', index_col='Nome')
data

data.loc['Roger','Idade'] = None
data

data.isnull()

pd.isnull(data['Idade'])

data.notnull()

mask = pd.notnull(data['Idade'])
mask

data[mask]

copy = data.sort_values("Idade", ascending=False, inplace=False)
copy

copy = data.sort_values("Idade", ascending=True, inplace=False, na_position='last')
copy

data.loc['Maria','Idade'] = 34
data

copy = data.sort_values(['Idade','Altura'], ascending = [True,False], inplace=False, na_position='first')
copy

data = pd.read_csv('pessoas.csv', index_col='Nome')
data

data.loc['Willian'] = (25 ,'Programador' ,1.75 )
data.loc['Lando'] = (22 ,'Programador' , 1.65)
data.loc['Max'] = (45 ,'Médico' ,1.68 )
data.loc['Sebastian'] = (35 ,'Médico' ,1.74 )
data.loc['Ana'] = (23 ,'Médico' ,1.7 )
data

grupos = data.groupby('Profissão')

for indice, grupo in grupos:
  print(indice)
  print(grupo)

grupos.get_group('Programador')

grupos = data.groupby(['Profissão','Idade'])
grupos.describe()
'''
# Atividades

data_corrida = pd.DataFrame({'Sede': ['Nova Iorque', 'São Paulo', 'Nova Iorque', 'Londres', 'Londres'],
                             'Piloto' : ['Mike Ross', 'Sebastian Thomas', 'Glen Are', 'Michael Schum', 'Luiz da Silva'],
                             'Mundiais': [10, 11, 0, 3, 44],
                             'Vitórias' : [321, 229, 12, 44, 1023]},
                             index=['X Racing', 'Equatorial', 'Typo', 'Blue Race', 'Capa Racing'])
data_corrida.index.name = 'Equipes'

print(data_corrida,end='\n\n')

print(data_corrida.loc['Blue Race'],end='\n\n')

print(data_corrida.iloc[4, 2],end='\n\n')

print(data_corrida[data_corrida['Mundiais'] >= 10])