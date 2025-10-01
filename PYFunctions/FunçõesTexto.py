# Funções de Texto

texto = 'olá, tudo bem?'
print(texto.capitalize())

texto1 = 'IsTo é EstraNHO'
print(texto1.lower())
print(texto1.upper())
print(texto1.swapcase())

texto2 = 'eu sou um ótimo programador python'
print(texto2.title())

texto3 = '1234567'
print(texto3.center(9))
print(texto3.center(14))
print(texto3.center(15, '-'))

texto4 = '1234567'
print(texto4.rjust(9))
print(texto4.ljust(9))

texto5 = '12121212'
print(texto5.count('12'))

texto6 = '12121212'
print(texto6.startswith('12'))
print(texto6.endswith('12'))

texto7 = 'me encontra 20 10 5'
pos = texto7.find('10')
print(pos)
pos = texto7.find('4')
print(pos)

texto7 = 'me encontra 20 10 5'
pos = texto7.index('10')
print(pos)

texto = 'Ol@ eu sou @ ful@n@'
novo_texto = texto.replace('@', 'a')
print(novo_texto)

texto = '10, 20, 30'
print(texto.split(','))

texto = 'olá isso é somente \n um teste \n não fique com medo'
print(texto.splitlines())

print('test3 '.isalpha())