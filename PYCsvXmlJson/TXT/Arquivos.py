arquivo = open('exemplo.txt', 'wt')
arquivo.write('Olá estou escrevendo no arquivo\n')
arquivo.write('Está é a segunda linha do arquivo')
arquivo.close()

print(' ======================================================= ')

lista = ['Ana', 'Fernando', 'João', 'Maria']
arquivo = open('nomes.txt', 'wt')
for i in lista:
    arquivo.write(i + '\n')
arquivo.close()

print(' ======================================================= ')

texto = 'Ana\nFernando\nJoão\nMaria'
arquivo = open('nomes2.txt', 'wt')
arquivo.write(texto)
arquivo.close()

print(' ======================================================= ')

lista = [str(i) + '\n' for i in range(0, 21)]
arquivo = open('numeros_3.txt', 'wt')
arquivo.writelines(lista)
arquivo.close()

print(' ======================================================= ')

with open ('exemplo_with.txt', 'wt') as arquivo:
    arquivo.write('Olá estou escrevendo no arquivo\n')
    arquivo.write('Está é a segunda linha do arquivo')

print(' ======================================================= ')

arquivo = open('exemplo.txt', 'rt')
lido = arquivo.read()
print(lido)
arquivo.close()

print(' ======================================================= ')

arquivo = open('exemplo.txt', 'rt')
lido = arquivo.read(10)
print(lido)
arquivo.close()

print(' ======================================================= ')

arquivo = open('exemplo.txt', 'rt')
primeira_linha = arquivo.readline()
segunda_linha = arquivo.readline()
print(primeira_linha)
print(segunda_linha)
arquivo.close()

print(' ======================================================= ')

arquivo = open('exemplo.txt', 'rt')
for linha in arquivo:
    print(linha)
arquivo.close()

print(' ======================================================= ')

with open('exemplo.txt', 'rt') as arquivo:
    for linha in arquivo:
        print(linha)