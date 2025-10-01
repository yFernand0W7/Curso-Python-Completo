import pandas as pd
import numpy as np

print(pd.Series([1,2,3,4,5]))

print(' ================================================ ')

print(pd.Series([1,2,3,4,5], dtype='i4'))

print(' ================================================ ')

print(pd.Series([1,2,3,4,5], dtype='i4', name= 'Meus números', index=['Um', 'Dois', 'Três', 'Quatro', 'Cinco']))

print(' ================================================ ')

minha_serie = pd.Series([1,2,3,4,5], dtype='i4', name= 'Meus números', index=['Um', 'Dois', 'Três', 'Quatro', 'Cinco'])

print(minha_serie['Um'])
print(minha_serie['Quatro'])
print(minha_serie.shape)

print(' ================================================ ')

minha_serie['Seis'] = 6
print(minha_serie)

print(' ================================================ ')

array = np.array([45.5, 50.5, 65.7, 98.7])
pesos = pd.Series(array, index=['Carlos', 'José', 'Maria', 'Fernanda'])
print(pesos)