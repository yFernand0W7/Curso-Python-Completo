import pandas as pd
import urllib3
from bs4 import BeautifulSoup

def faz_requisicao(site):
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    manager = urllib3.PoolManager()
    return manager.request('GET', site, headers={'User-Agent': 'Mozilla/5.0'})

def le_site(site):
    response = faz_requisicao(site)
    return BeautifulSoup(response.data, 'html.parser')

def func_le_paises():
    bs = le_site('https://pt.wikipedia.org/wiki/Lista_de_pa%C3%ADses_por_riqueza_total')
    table = bs.find('table', style='text-align: right')
    if table is None:
        raise Exception('Tabela não encontrada')
    
    corpo = table.find('tbody')
    if corpo is None:
        raise Exception('Corpo da tabela não encontrado')
    
    items = corpo.find_all('tr')
    paises = []
    for item in items:
        dados = item.find_all('td')
        linha = [dado.text.strip() for dado in dados]  # pega o texto sem \n
        if len(linha) > 0:
            paises.append(linha)
    return paises

# Teste
resultado = func_le_paises()
for r in resultado[:5]:  # mostra só os 5 primeiros
    print(r)


print('\n\n')
print('\n\n')

# Coloca em um DataFrame do Pandas
data = pd.DataFrame(resultado, columns=['Posição', 'País', 'Riqueza Total por Bilhões'])
data.set_index('Posição', inplace=True)
print(data)