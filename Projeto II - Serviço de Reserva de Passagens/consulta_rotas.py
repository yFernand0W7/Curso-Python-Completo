# Aplicação Flask para consulta de rotas em um banco de dados PostgreSQL
# Aplicação rodado no AWS EC2

import psycopg2
from flask import Flask, request

app = Flask(__name__)

@app.route('/consulta',methods=['GET'])
def consulta():
        argumentos = request.args
        origem = argumentos.get('origem')
        hora = str(argumentos.get('hora'))
        ret = []
        con = psycopg2.connect(host='database-1.crkw8ek8uiwb.sa-east-1.rds.amazonaws.com',database='rotas', user='postgres', password='')
        con.autocommit = True
        cur = con.cursor()
        cur.execute("select * from horarios where origem = '" + origem + "' and hora='" + hora + "'")
        recset = cur.fetchall()
        for rec in recset:
                ret.append(str(rec))
        con.close()
        return ret

if __name__ == "__main__":
        app.run(host="0.0.0.0",port=5005)