# Funções Data e Hora

import datetime

data_completa = datetime.datetime.now()

data = data_completa.date()
hora = data_completa.time()

print(data_completa)
print(data)
print(hora)

print(' ========================= ')

data_completa = datetime.datetime.now()

data = data_completa.date()
hora = data_completa.time()

print('Dia', data_completa.day)
print('Mês', data_completa.month)
print('Ano', data_completa.year)
print('Minuto', data_completa.hour)
print('Minuto', data_completa.minute)
print('Minuto', data_completa.second)

data = datetime.date(2005,1,11)
print(data)
data = datetime.date(day= 11, month= 1, year= 2005)
print(data)
print(type(data))

hora = datetime.time(10,20,30)
print(hora)

data = datetime.datetime(2005,1,11,10,20,30)
print(data)

atual = datetime.datetime.now()
current_time = atual.strftime("%d/%m/%y %H:%M:%S")
print(current_time)

data = datetime.datetime(2009,9,30,10,30,20)
print(data.strftime('%A - %a'))
print(data.strftime('%B - %b'))
print(data.strftime('%H - %I'))
print(data.strftime('%I - %p'))

data1 = datetime.datetime(2020,10,20)
data2 = datetime.datetime(2020,11,20)
diferenca = data2 - data1
print(diferenca)
print(type(diferenca))

from datetime import datetime, timedelta

data_atual = datetime.now()
print(data_atual)
datafutura1 = data_atual + timedelta(weeks=4)
datafutura2 = data_atual + timedelta(days=30)
datafutura3 = data_atual + timedelta(hours=12)
datafutura4 = data_atual + timedelta(minutes=60)

print(datafutura1)
print(datafutura2)
print(datafutura3)
print(datafutura4)

data_2000 = datetime(2000,1,1,0,0,0)
data_agora = datetime.now()
diferenca = data_agora - data_2000

print("Desde o ano 2000 passou ", diferenca.days, " dias")
print("Desde o ano 2000 passou ", diferenca.seconds, " segundos")
print("Desde o ano 2000 passou ", diferenca.microseconds, " microsegundos")
                                            
anos = int(diferenca.days/365)
meses = anos * 12

print("Desde o ano 2000 passou ", anos, " anos")
print("Desde o ano 2000 passou ", meses, " meses")

print(diferenca)

data_txt = input("Digite a data no fomato dia/mês/ano:")
datetime = datetime.strptime(data_txt,"%d/%m/%Y")
print(datetime)
print(type(datetime))