import re
from re import findall, split, sub

texto = '00123451'
info = re.search('1', texto)
if info != None:
    print('Encontrado ocorrência em', info.span())
    print('O que foi encontrado ', info.group())
else:
    print('Nada foi encontrado')

print(' ============================================ ')

texto1 = '00123451'
info = findall('1', texto1)
print(info)

print(' ============================================ ')

texto2= '001234510'
info = split('1', texto2)
print(info)

print(' ============================================ ')

texto3 = '001234510'
info = sub('1', '#', texto3)
print(info)