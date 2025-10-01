from os import path
arquivo_existe = path.exists('exemplo.txt')

if arquivo_existe:
    print('O arquivo existe')
else:
    print('O arquivo não existe')

print(' ======================================== ')

from os import path
arquivo_existe = path.exists(r'C:\Users\User\Documents\Trilha Engenharia de Dados\PYCsvXmlJson\TXT\nomes.txt')

if arquivo_existe:
    print('O arquivo existe')
else:
    print('O arquivo não existe')

print(' ======================================== ')

import os
if arquivo_existe == True:
    print('O arquivo nomes.txt será excluído')
    os.remove('nomes.txt')
else:
    print('O arquivo não existe')

print(' ======================================== ')

file = open('teste.txt', 'w')
try:
    file.write('hello world')
finally:
    file.close()

print(' ======================================== ')

import os
try:
    os.remove('errerere.txt')
except Exception as error:
    print('Ocorreu um erro: ' + str(error))