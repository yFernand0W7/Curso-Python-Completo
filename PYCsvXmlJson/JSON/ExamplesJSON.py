import os
from os import path, makedirs
import json

idades = {
    'Rogério': 20,
    'Maria': 34,
    'Pedro': 18
}

print(json.dumps(idades, ensure_ascii=False))

DadosPessoas = {
    'Fernando': {
        'CPF': '39695363830',
        'Sexo': 'Masculino',
        'Endereço': 'Casa 177',
        'Idade' : 20
    },
    'Rodrigo': {
        'CPF': '123456788',
        'Sexo': 'Masculino',
        'Endereço': 'Casa 187',
        'Idade' : 34,
        'Filhos': ["Rodrigo", "Lucas"]
    }
}

# Caminho da pasta onde quer salvar
caminho_pasta = r"C:\Users\User\Documents\Trilha Engenharia de Dados\PYCsvXmlJson\JSON"
# Cria a pasta se não existir
makedirs(caminho_pasta, exist_ok=True)

# Caminho completo do arquivo
caminho_arquivo = path.join(caminho_pasta, "exemplo.json")

texto = json.dumps(DadosPessoas, indent=4, ensure_ascii=False)
print(texto)

with open(caminho_arquivo, 'wt', encoding='utf-8') as arquivo:
    arquivo.write(texto)

# Transformando arquivo JSON em um dicionário em PY para leitura

dicionario = None
with open(r'C:\Users\User\Documents\Trilha Engenharia de Dados\PYCsvXmlJson\JSON\exemplo.json', 'r') as arquivo:
    arquivo_lido = arquivo.read()
    dicionario = json.loads(arquivo_lido)

print(dicionario)
print(type(dicionario))
print(dicionario['Rodrigo']['Idade'])