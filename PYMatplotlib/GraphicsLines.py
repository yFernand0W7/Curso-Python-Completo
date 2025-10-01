import matplotlib.pyplot as plt
import numpy as np

print(' 1º Gráfico ')

x = np.array([1,2,3,4,5])
y = np.array([2,4,6,8,10])

plt.bar(x,y, color='r', width=0.3)
plt.show()

print(' ==================== ')
print(' 2º Gráfico ')

y = np.array([1,2,3])
x = np.array(['Um', 'Dois', 'Três'])
plt.barh(x,y, color='r', height=0.4)

plt.title('Gráfico de Barras')
plt.xlabel('Números')
plt.ylabel('Valores')
plt.show()

print(' ==================== ')
print(' 3º Gráfico ')

valores_esquerda = np.arange(0,6)
valores_direita = np.arange(6,0, -1)
ys = np.arange(6)

plt.barh(ys, valores_esquerda, color='y')
plt.barh(ys, -valores_direita, color='c')

plt.legend('a', 'b')

plt.title('Gráfico de Barras Dividido')
plt.ylabel('Valores de Y')
plt.xlabel('Valores esquerda vs direita')
plt.show()

print(' ==================== ')
print(' 4º Gráfico ')

xs = np.array(['Janeiro','Fevereiro','Março','Abril'])
time1 = np.array([5,10,15,20])
time2 = np.array([1,2,4,9])
time3 = np.array([5,8,2,2])
time4 = np.array([6,7,2,1])

plt.bar(xs,time1, color='red', width =0.5)
plt.bar(xs,time2,bottom=time1, color='yellow', width =0.5)
plt.bar(xs,time3,bottom=time2+time1  ,color='orange', width =0.5)
plt.bar(xs,time4,bottom=time1+time2+time3 , color='green', width =0.5)

plt.title("Rendimento no Esporte")
plt.xlabel("Meses")
plt.ylabel("Gols")
plt.legend(['Time1','Time2','Time3','Time4'])
plt.show()