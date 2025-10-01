# Slicing

nome = 'Fernando Perinotto'
nome1 = nome[:9]
nome2 = nome[9:]

print(nome1)
print(nome2)

texto = str(input('Digite qualquer texto: '))
if any(vogal in texto for vogal in 'aeiou'):
    print('O texto contém pelo menos uma vogal!')
else:
    print('O texto não contém vogais')