from flask import Flask, jsonify, request
from pyngrok import ngrok

app = Flask(__name__)

# Abre um túnel para a porta 5000
public_url = ngrok.connect(5000)
print("URL pública:", public_url)

@app.route('/')
def padrao():
    return 'Escolha um dos métodos'

@app.route('/cotacao/')
def cotacao():
    return jsonify({'cotacao': 5.34})

@app.route('/conversao/<float:val>')
def conversao(val):
    return str(val * 5.34)

@app.route('/cotacaocompleta/', methods=['GET'])
def cotacaocompleta():
    argumentos = request.args
    valor = float(argumentos.get('valor'))
    mes = argumentos.get('mes')

    total = 0.0
    if mes == 'janeiro':
        total = valor * 5.50
    elif mes == 'fevereiro':
        total = valor * 5.45
    elif mes == 'marco':
        total = valor * 5.40
    elif mes == 'abril':
        total = valor * 5.35
    elif mes == 'maio':
        total = valor * 5.30
    elif mes == 'junho':
        total = valor * 5.25
    else:
        return "Mês inválido", 400

    return str(total)

@app.route('/tabela/')
def tabela():
    return jsonify({
        'janeiro': 5.50,
        'fevereiro': 5.45,
        'marco': 5.40,
        'abril': 5.35,
        'maio': 5.30,
        'junho': 5.25
    })

if __name__ == "__main__":
    app.run(port=5000)