import requests

# coloque a URL pública que aparece no terminal ao rodar o Flask
url = "https://haggadistic-oswaldo-unorthographical.ngrok-free.dev/cotacao/"
x = requests.get(url)
print("Resposta bruta:", x.text)
print("Resposta em JSON:", x.json())


print(' ================================================= ')


url = "https://haggadistic-oswaldo-unorthographical.ngrok-free.dev"
x = requests.get(url)
print(x.text)


print(' ================================================= ')


url = "https://haggadistic-oswaldo-unorthographical.ngrok-free.dev/conversao/10.0"
x = requests.get(url)
print(x.text)


print(' ================================================= ')


url = "https://haggadistic-oswaldo-unorthographical.ngrok-free.dev/cotacaocompleta/?valor=10.0&mes=marco"
x = requests.get(url)
print(x.text)


print(' ================================================= ')


url =  "https://haggadistic-oswaldo-unorthographical.ngrok-free.dev/tabela/"
x = requests.get(url)
print(x.json())