import os
os.mkdir('pasta')

os.rmdir('pasta') # A pasta deve estar vazia

for i in range(0,11):
    nome_pasta = 'pasta' + str(i)
    try:
        os.mkdir(nome_pasta)
    except:
        pass

    try:
        open(nome_pasta + '/texto.txt', 'wt').close()
    except:
        pass

print(' ========================================= ')

for i in range(0, 11):
    nome_pasta = 'pasta' + str(i)
    try:
        os.remove(nome_pasta + '/texto.txt')
    except:
        pass

    try:
        os.rmdir(nome_pasta)
    except:
        print('Falha ao excluir a pasta', nome_pasta)

print(' ========================================= ')

import shutil
for i in range(0, 11):
    nome_pasta = 'pasta' + str(i)

try:
    shutil.rmtree(nome_pasta)
except:
    print('Falha ao excluir a pasta', nome_pasta)