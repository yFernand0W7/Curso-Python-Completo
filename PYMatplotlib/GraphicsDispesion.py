import matplotlib.pyplot as plt
import numpy as np


x = numpy.arange(0,10)
y = numpy.array([1,4,9,12,4,7,4,9,2,1])

plt.scatter(x,y)
plt.title("Gráfico de Dispersão")
plt.show()

import matplotlib.pyplot as plt
import numpy 

plt.style.use('bmh')
x = numpy.arange(0,10)
y = numpy.array([1,4,9,12,4,7,4,9,2,1])

cores = numpy.array(['r','r','g','b','b','r','y','brown','pink','gray'])

plt.scatter(x,y, c=cores, marker='o', s=200)
plt.title("Gráfico de Dispersão")
plt.show()

import matplotlib.pyplot as plt
import numpy 

plt.style.use('bmh')
x = numpy.arange(0,10)
y = numpy.array([1,4,9,12,4,7,4,9,2,1])
z = numpy.array([100,50,150,200,100,120,130,80,90,144])

cores = numpy.array(['r','r','g','b','b','r','y','brown','pink','gray'])

plt.scatter(x,y, c=cores, marker='o', s=z)
plt.title("Gráfico de Dispersão")
plt.show()

import matplotlib.pyplot as plt
import numpy

plt.style.use('bmh')
x = numpy.arange(0,10)
y = numpy.array([1,4,9,12,4,7,4,9,2,1])

z = numpy.array([25,50,75])
z_indices = numpy.array([0,2,1,1,1,0,2,1,1,0])

cores = numpy.array(['r','g','b'])
z_cores = numpy.array([0,1,1,0,1,2,2,0,1,0])

plt.scatter(x,y, c=cores[z_cores], marker='o', s=z[z_indices])
plt.title("Gráfico de Dispersão")
plt.show()

import matplotlib.pyplot as plt
import numpy 

plt.style.use('bmh')
x = numpy.arange(0,10)
y = numpy.array([1,4,9,12,4,7,4,9,2,1])

z = numpy.array([125,250,375])
z_indices = numpy.array([0,2,1,1,1,0,2,1,1,0])

cores = numpy.array(['r','g','b'])
z_cores = numpy.array([0,1,1,0,1,2,2,0,1,0])

z_bordas = numpy.array([2,0,0,1,2,1,1,1,2,1])

plt.scatter(x,y, c=cores[z_cores], marker='^', s=z[z_indices], edgecolors=cores[z_bordas], linewidth=2)
plt.title("Gráfico de Dispersão")
plt.show()

import matplotlib.pyplot as plt
import numpy 

plt.style.use('bmh')
x = numpy.arange(0,10)
y = numpy.array([1,4,9,12,4,7,4,9,2,1])

x1 = numpy.arange(3,13)
y1 = numpy.array([4,4,5,12,4,7,7,9,9,1])


z = numpy.array([125,250,375])
z_indices = numpy.array([0,2,1,1,1,0,2,1,1,0])

cores = numpy.array(['r','g','b'])
z_cores = numpy.array([0,1,1,0,1,2,2,0,1,0])

z_bordas = numpy.array([2,0,0,1,2,1,1,1,2,1])

plt.scatter(x,y, c=cores[z_cores], marker='^', s=z[z_indices], edgecolors=cores[z_bordas], linewidth=2)

plt.scatter(x1,y1, c=cores[z_cores], marker='o', s=z[z_indices], edgecolors=cores[z_bordas], linewidth=2)


plt.title("Gráfico de Dispersão")
plt.show()

import matplotlib.pyplot as plt
import numpy 
plt.style.use("default")

x = np.random.randint(10,size=10)
y = np.random.randint(10,size=10)
x2 = np.random.randint(10,size=10)
y2 = np.random.randint(10,size=10)

plt.scatter(x,y, label='Meninos')
plt.scatter(x2,y2, label='Meninas')
plt.title("Gráfico de Dispersão")
plt.legend()
plt.show()