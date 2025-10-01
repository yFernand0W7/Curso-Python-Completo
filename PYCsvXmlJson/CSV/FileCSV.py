import csv
with open('pessoas.csv', 'w', newline='', encoding='utf-8') as arquivo:
    escritorCsv = csv.writer(arquivo,delimiter=',')
    escritorCsv.writerow(["id", "nome", "profissão", "altura"])
    escritorCsv.writerow(["1", "Fernando", "Eng. de Dados", 1.80])
    escritorCsv.writerow(["2", "Maria", "Professora", 1.73])
    escritorCsv.writerow(["3", "Rodrigo", "Dev", 1.77])
    escritorCsv.writerow(["4", "Irene", "Tec. Informática", 1.69])

print(' ======================================================= ')

linhas = [["id", "nome", "profissão"],
          ["1", "Fernando", "Eng. de Dados"],
          ["2", "Maria", "Professora"],
          ["3", "Rodrigo", "Dev"],
          ["4", "Irene", "Tec. Informática"]]

with open('pessoas2.csv', 'w', newline='', encoding='utf-8') as file:
    escritorCsv = csv.writer(file)
    escritorCsv.writerows(linhas)

print(' ======================================================= ')

# Abrindo e lendo primeiro arquivo CSV criad
with open('pessoas.csv', 'r') as arquivo:
    leitor = csv.reader(arquivo, delimiter=',')
    for linha in leitor:
        print(linha)