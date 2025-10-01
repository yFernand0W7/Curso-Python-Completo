import re
from re import search, findall

texto = 'existem 64 predios com 700 metros'
info = search('predios', texto)
if info != None:
    print('Encontrado ocorrência em: ', info.span())
    print('O que foi encontrado: ', info.group())
else:
    print('Nada foi encontrado')

texto1 = 'ABCDefgHI123'

info1 = findall('[Ae3]', texto1)
info2 = findall('[A-Z]', texto1)
info3 = findall('[a-z]', texto1)
info4 = findall('[0-9]', texto1)
info5 = findall('[A-Za-z]', texto1)

print(info1)
print(info2)
print(info3)
print(info4)
print(info5)

texto = 'existem 64 predios com 700 metros'
# | => or
info = findall('predios|metros', texto)
print(info)

texto = 'ABCDefgHI123'
info = findall('[A-Z]|[0-9]',texto)
print(info)

texto = 'existem 64 predios com 700 metros'
info = search("^existem", texto)
if info !=None:
  print("Encontrado ocorrencia em ", info.span())
  print("O que foi encontrado: ", info.group())

import re
texto = 'existem 64 predios com 700 metros'
info = search("metros$", texto)
if info !=None:
  print("Encontrado ocorrencia em ", info.span())
  print("O que foi encontrado: ", info.group())