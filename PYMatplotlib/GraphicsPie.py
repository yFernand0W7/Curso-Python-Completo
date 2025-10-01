import matplotlib.pyplot as plt
import numpy as np

print(' 1º Gráfico')

classes = np.array(['Classe baixa','Classe média','Classe alta'])
dados = np.array([10,30,80])
cores = np.array(['r','g','y'])
plt.pie(dados, labels=classes, colors=cores)
plt.title("Distribuição de Classes")
plt.legend(classes, loc='upper left')
plt.show()

print(' =================== ')
print(' 2º Gráfico')

classes = np.array(['Classe baixa','Classe média','Classe alta'])
dados = np.array([10,30,80])
cores = np.array(['r','g','y'])

plt.figure(figsize=(7,7))
plt.pie(dados, labels=classes, colors=cores, shadow=True, startangle=90)
plt.title("Distribuição de Classes")
plt.legend(classes, loc='upper right')
plt.show()

print(' =================== ')
print(' 3º Gráfico')

classes = np.array(['Classe baixa','Classe média','Classe alta'])
dados = np.array([10,30,80])
cores = np.array(['r','g','y'])
offsets = np.array([0.2,0.03,0.03])

plt.figure(figsize=(7,7))
plt.pie(dados, labels=classes, colors=cores, shadow=True, startangle=90, radius=0.8, explode=offsets)
plt.title("Distribuição de Classes")
plt.legend(classes, loc='upper right')
plt.show()

print(' =================== ')
print(' 4º Gráfico')

classes = np.array(['Classe baixa','Classe média','Classe alta'])
dados = np.array([10,30,80])
cores = np.array(['r','g','y'])
offsets = np.array([0.2,0.03,0.03])

edge_props = {
    'linewidth' : 1,
    'edgecolor' : 'black' ,
    'linestyle' : 'solid'
}

text_props = {
    'color' : 'black',
    'style' : 'oblique' ,
    'size' : 8
}

plt.figure(figsize=(7,7))
plt.pie(dados, labels=classes, colors=cores, shadow=True, startangle=90, 
        radius=0.8, explode=offsets, wedgeprops=edge_props, textprops = text_props, autopct= lambda value: '%.2f %s' % (value, '%') )


plt.title("Distribuição de Classes")
plt.legend(classes, loc='upper right')
plt.show()