# Teste de API Client
# Teste de consulta de rotas na aplicação Flask rodando no AWS EC2

import requests
x = requests.get('http://ec2-15-228-190-95.sa-east-1.compute.amazonaws.com:5005/consulta?hora=10:30&origem=Novo%20Hamburgo')
print(x.text)