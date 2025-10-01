import matplotlib.pyplot as plt
import numpy as np

print(' 1º Gráfico ')

x = np.arange(0,10,0.5)
y = x**6

plt.plot(x,y, c='Red')

plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.title("A função y = x**6")
plt.show()

print(' ======================== ')
print(' 2º Gráfico ')

x = np.arange(0,10)
y = 2*x + 1

plt.xlabel("Vendas")
plt.ylabel("Temperatura")
plt.title("Gráfico de Vendas")

plt.plot(x,y, c='Red', linewidth=5)

plt.show()

print(' ======================== ')
print(' 3º Gráfico ')

x = np.arange(0,10)
y = 5*x + 1

plt.xlabel("Vendas")
plt.ylabel("Temperatura")
plt.title("Gráfico de Vendas")

plt.plot(x,y, c='b', linewidth=6.5, linestyle='dashed')

plt.show()

print(' ======================== ')
print(' 4º Gráfico ')

x = np.arange(0,10)
y = 5*x + 1

plt.xlabel("Vendas")
plt.ylabel("Temperatura")
plt.title("Gráfico de Vendas")

plt.plot(x,y, c='g', linewidth=6.5, linestyle='dashdot')

plt.show()

# Legendas de Transparência

print(' ======================== ')
print(' 5º Gráfico ')

x1 = np.arange(0,20,0.5)
y1 = np.cos(x1)

x2 = np.arange(0,20,0.5)
y2 = np.cos(x2) * 2

plt.xlabel('Vendas')
plt.ylabel('Temperatura')
plt.title('Gráfico de Vendas')

plt.plot(x1,y1, c='g', linewidth=6.5, linestyle='dashed', label='Vendas')
plt.plot(x2,y2, c='b', linewidth=3.5, linestyle='solid', label='Temperatura')
plt.legend(loc='lower right')
plt.show()

print(' ======================== ')
print(' 6º Gráfico ')

x1 = np.arange(0,20,0.5)
y1 = np.cos(x1)

x2 = np.arange(0,20,0.5)
y2 = np.cos(x2) * 2

plt.xlabel('Vendas')
plt.ylabel('Temperatura')
plt.title('Gráfico de Vendas')

plt.plot(x1,y1, c='g', linewidth=6.5, linestyle='dashed', label='Vendas', alpha=0.5)
plt.plot(x2,y2, c='b', linewidth=3.5, linestyle='solid', label='Temperatura')
plt.legend(loc='lower right')
plt.show()

# Marcadores

print(' ======================== ')
print(' 7º Gráfico ')

x1 = np.arange(0,19)
y1 = -x1 ** 4

plt.xlabel('Eixo X')
plt.ylabel('Eixo Y')
plt.title('Gráfico da função y = -x ** 4')

plt.plot(x1,y1, c='g', linewidth=3.5, linestyle= 'solid', marker= 'o')
plt.show()

print(' ======================== ')
print(' 8º Gráfico ')

x1 = np.arange(0,20,0.5)
y1 = np.cos(x1)

x2 = np.arange(0,20,0.5)
y2 = np.cos(x2) * 2

plt.xlabel('Vendas')
plt.ylabel('Temperatura')
plt.title('Gráfico de Vendas')

plt.plot(x1,y1, c='g', linewidth=1.5, linestyle='dashed', label='Vendas', marker='+')
plt.plot(x2,y2, c='b', linewidth=1, linestyle='solid', label='Temperatura', marker='D')
plt.legend(loc='lower right')
plt.show()

print(' ======================== ')
print(' 9º Gráfico ')

x1 = np.arange(0,20,0.5)
y1 = np.cos(x1)

x2 = np.arange(0,20,0.5)
y2 = np.cos(x2) * 2

plt.xlabel('Vendas')
plt.ylabel('Temperatura')
plt.title('Gráfico de Vendas')

plt.plot(x1,y1, c='g', linewidth=1.5, linestyle='dashed', label='Vendas', marker='+')
plt.plot(x2,y2, c='b', linewidth=1, linestyle='solid', label='Temperatura', marker='D',
         markersize='6', markerfacecolor= 'red', markeredgecolor='green')
plt.legend(loc='lower right')
plt.show()

print(' ======================== ')
print(' 10º Gráfico ')

x1 = np.arange(1,99)
y1 = x1**2

plt.plot(x1,y1, c='r')
plt.grid()
plt.show()

print(' ======================== ')
print(' 11º Gráfico ')

x1 = np.arange(1,99)
y1 = x1**2

plt.plot(x1,y1, c='r')
plt.grid(c= 'b', ls = 'dotted', lw=1.5, alpha=0.50)
plt.show()

print(' ======================== ')
print(' 12º Gráfico ')

x1 = np.arange(1,99)
y1 = x1**2

plt.style.use('ggplot')
plt.grid(c= 'gray')
plt.plot(x1,y1)
plt.show()

print(' ======================== ')
print(' 13º Gráfico ')

x1 = np.arange(0,20,0.5)
y1 = x1*2

x2 = np.arange(0,20,0.5)
y2 = np.sin(x2)

plt.subplot(1,2,1)
plt.title("A primeira função")
plt.plot(x1,y1, c='g', lw = '6.5', ls='dashed')

plt.subplot(1,2,2)
plt.title("A segunda função")
plt.plot(x2,y2, c='r', lw= '3.5', ls='solid')

plt.show()

print(' ======================== ')
print(' 14º Gráfico ')

x1 = np.arange(0,20,0.5)
y1 = np.cos(x1)

x2 = np.arange(0,20,0.5)
y2 = np.cos(x1)*2

plt.subplot(1,2,1)
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.title("A primeira função coseno")
plt.plot(x1,y1, c='g', lw='6.5', ls='dashed', label='y=cos(x)')
plt.legend(loc='lower right')
plt.ylim(-3, 2)


plt.subplot(1,2,2)
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.title("A segunda função coseno")
plt.plot(x2,y2, c='b', lw='3.5', ls='solid', label='y=cos(x)*2')
plt.legend(loc='lower right')
plt.ylim(-3, 2)

plt.tight_layout()
plt.show()

print(' ======================== ')
print(' 14º Gráfico ')

x1 = np.arange(0,20,0.5)
y1 = np.cos(x1)

x2 = np.arange(0,20,0.5)
y2 = np.cos(x1)*2

plt.subplot(2,2,1)
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.title("A primeira função coseno")
plt.plot(x1,y1, c='g', lw='6.5', ls='dashed', label='y=cos(x)')
plt.legend(loc='lower right')
plt.ylim(-3, 2)

plt.subplot(2,2,2)
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.title("A primeira função coseno")
plt.plot(x1,y1, c='r', lw='6.5', ls='dashed', label='y=cos(x)')
plt.legend(loc='lower right')
plt.ylim(-3, 2)


plt.subplot(2,2,3)
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.title("A segunda função coseno")
plt.plot(x2,y2, c='b', lw='3.5', ls='solid', label='y=cos(x)*2')
plt.legend(loc='lower right')
plt.ylim(-3, 2)

plt.subplot(2,2,4)
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.title("A segunda função coseno")
plt.plot(x2,y2, c='y', lw='3.5', ls='solid', label='y=cos(x)*2')
plt.legend(loc='lower right')
plt.ylim(-3, 2)

plt.subplots_adjust(hspace=0.8, wspace=0.4)
plt.suptitle("Meus gráficos",y=1.03 )

plt.show()