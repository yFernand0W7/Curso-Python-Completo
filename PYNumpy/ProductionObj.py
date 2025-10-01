import numpy as np

array1 = np.zeros(9)
array2 = np.ones(3)
array3 = np.empty(6)
array4 = np.identity(4)

print(array1, end='\n\n')
print(array2, end='\n\n')
print(array3, end='\n\n')
print(array4, end='\n\n')

print(' ================================= ')

array1 = np.zeros((3,3))
array2 = np.ones((4,4))
print(array1, end='\n\n')
print(array2, end='\n\n')

print(' ================================= ')

array1 = np.arange(9)
array2 = np.arange(4,16)
print(array1, end='\n\n')
print(array2, end='\n\n')

print(' ================================= ')

array1 = np.arange(2, 16+1, 2)
print(array1, end='\n\n')

print(' ================================= ')

array = np.full((4,4), 10)
print(array)

print(' ================================= ')

array_float = np.random.rand(4,4)
array_int = np.random.randint(5,10, (5,5))

print(array_float)
print(array_int)