from numpy.core.fromnumeric import ptp
import numpy

# 64 Bytes
ponto_flutuante = numpy.float64(1000.34)

# 32 Bytes
ponto_flutuante2 = numpy.float32(552.32)

print(ponto_flutuante, type(ponto_flutuante))
print(ponto_flutuante2, type(ponto_flutuante2))

print(' ==================================== ')

int8 = numpy.int8(20)
int16 = numpy.int16(1000)
uint8 = numpy.uint8(34)
uint16 = numpy.uint16(344)
float16 = numpy.float16(16)

print(int8, type(int8))
print(int16, type(int16))
print(uint8, type(uint8))
print(uint16, type(uint16))
print(float16, type(float16))

print(' ==================================== ')

array = numpy.array([1,2,3,4,5,6,7,8,9,0])
print(array)
print(type(array))
print(array.dtype)

print(' ==================================== ')


array = numpy.array([1,2,3,4,5,6,7,8,9,0], dtype=int8)
print(array)
print(type(array))
print(array.dtype)

print(' ==================================== ')


array = numpy.array(["1,2,3,4,5,6,7,8,9,0"], dtype=numpy.str_)
print(array)
print(type(array))
print(array.dtype)

print(' ==================================== ')

array = numpy.array(['abc', 'def', 'ghi'], dtype= 'S3')
print(array)
print(array.dtype)
print(array.itemsize)
print(array.nbytes)

print(' ==================================== ')

# Create Types

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

array = numpy.array([Pessoa('Fernando', 45), Pessoa('Rodrigo', 23)])
print(array)
print(type(array))
print(array.dtype, end='\n\n')

print(array[0].nome, array[1].idade)

print(' ==================================== ')

tipo_pessoa = numpy.dtype([('nome', 'S10'), ('idade', 'i4')])

array = numpy.array([('Rodrigo', 24), ('Fernando', 45)], dtype= tipo_pessoa)

print(array)
print(type(array))
print(array.dtype)

print(' ==================================== ')
# Propriedades de Arrays

import numpy as np

array = np.array([1,2,3,4,5,6,7,8,9,0])
print(array)
print(array.ndim)
print(array.size)
print(len(array))
print(array.shape)

print(' ==================================== ')

array2 = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])
print(array2)
print(array2.ndim)
print(array2.size)
print(len(array2))
print(array2.shape)

print(' ==================================== ')

tipo_pessoa = numpy.dtype([('nome', 'S10'), ('idade', 'i4')])

array = numpy.array([('Rodrigo', 24), ('Fernando', 45)], dtype= tipo_pessoa)
print(array)
print(array.ndim)
print(array.size)
print(len(array))
print(array.shape)