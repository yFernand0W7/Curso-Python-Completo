import matplotlib.pyplot as plt
import numpy as np

print(' 1º Gráfico ')

arr1 = np.array([1,2,3,4])
arr2 = np.array([5,6,7,8])

plt.plot(arr1, arr2)
plt.show()

print(' ======================== ')
print(' 2º Gráfico ')

x = np.array([1,2,3,4,5,6,7])
y = x * 2


plt.plot(x,y)
plt.show()

print(' ======================== ')
print(' 3º Gráfico ')

y = np.array([-2,2,10,4,5])
x = np.array(["segunda","terça","quarta","quinta","sexta"])
plt.plot(x,y)
plt.show()

print(' ======================== ')
print(' 4º Gráfico ')

x1 = np.array([1,2,3,4,5])
y1 = x1 * 2

x2 = np.array([5,10,15])
y2 = x2 * 2

plt.plot(x1,y1)
plt.plot(x2,y2)
plt.show()

print(' ======================== ')
print(' 5º Gráfico ')

x1 = np.array([1,2,3,4,5])
y1 = x1 * 2

x2 = np.array([5,10,15])
y2 = x2 + 2

plt.plot(x1,y1)
plt.plot(x2,y2)
plt.show()

print(' ======================== ')
print(' 6º Gráfico ')

x1 = np.arange(0,10)
y1 = x1 * 2

x2 = np.arange(0,10)
y2 = x1 ** 2

plt.plot(x1,y1)
plt.plot(x2,y2)
plt.show()

print(' ======================== ')
print(' 7º Gráfico ')

x1 = np.arange(0,10)
y1 = x1 * 2

x2 = np.arange(0,10)
y2 = x1 ** 2

plt.plot(x1,y1)
plt.plot(x2,y2)
plt.xlim(0,10)
plt.ylim(-1,50)
plt.show()

print(' ======================== ')
print(' 8º Gráfico ')

plt.plot(x1,y1)
plt.plot(x2,y2)
plt.axis([0,10,-1,50])
plt.show()

print(' ======================== ')
print(' 9º Gráfico ')

x = np.array([i for i in range (1,6)])
y = x * 2

plt.xlabel('Vendas')
plt.ylabel('Temperatura')
plt.title('Gráfico de Vendas', y=1.10)
plt.plot(x,y)
plt.show()

print(' ======================== ')
print(' 10º Gráfico ')

x = np.array([i for i in range (1,6)])
y = x * 2

plt.xlabel('Vendas')
plt.ylabel('Temperatura')
plt.title('Gráfico de Vendas', y=1.10, loc='left', x= 0.10)
plt.plot(x,y)
plt.show()

print(' ======================== ')
print(' 11º Gráfico ')

font_props = {
    'family': 'arial',
    'color': 'blue',
    'weight': 'bold',
    'size': 16
}

x = np.arange(0,20,0.5)
y = x**6

plt.xlabel('Vendas', fontdict= font_props)
plt.ylabel('Temperatura', fontdict= font_props)
plt.title('Gráfico de Vendas', fontdict= font_props)

plt.plot(x,y)
plt.show()

print(' ======================== ')
print(' 12º Gráfico ')

font_props = {
    'family': 'DejaVu Sans',
    'color': 'blue',
    'weight': 'bold',
    'size': 18
}

font_props2 = {
    'family': 'DejaVu Sans',
    'color': 'red',
    'weight': 'bold',
    'size': 18
}

x = np.arange(-10,10,0.1)
y = x**2

plt.text(-5,50, 'É uma parábola', fontdict= font_props2)
plt.xlabel('Vendas', fontdict= font_props)
plt.ylabel('Temperatura', fontdict= font_props)
plt.title('Gráfico de Vendas', fontdict= font_props)

plt.plot(x,y)
plt.show()

print(' ======================== ')
print(' 13º Gráfico ')

font_props = {
    'family': 'DejaVu Sans',
    'color': 'blue',
    'weight': 'bold',
    'size': 18
}

font_props2 = {
    'family': 'DejaVu Sans',
    'color': 'red',
    'weight': 'bold',
    'size': 18
}

x = np.arange(-10,10,0.1)
y = x**2

plt.figure(figsize=(10,10))

plt.text(-5,50, 'É uma parábola', fontdict= font_props2)
plt.xlabel('Vendas', fontdict= font_props)
plt.ylabel('Temperatura', fontdict= font_props)
plt.title('Gráfico de Vendas', fontdict= font_props)

plt.plot(x,y)
plt.show()