import numpy as np
array = np.array([[1,2,3,4],
                  [5,6,7,8]])
for i in array:
    for j in i:
        print(j)

print(' ================================== ')

for x in np.nditer(array, order='F'): # Retirando order='F', faz por linha
    print(x)

print(' ======================================= ')

array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

print(array, end='\n\n')

array[0] = [1,2,4]
print(array)

print(' ======================================= ')

array[1, 1:3] = [0, 0]
print(array)

print(' ======================================= ')

array[0,0] = 10
print(array)

print(' ======================================= ')

array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

array[:,2] = [0,0,0]
print(array)

print(' ======================================= ')

array = np.array([1,2,3,4])
array2 = np.append(array, [5,6,7,8])

print(array2)

print(' ======================================= ')

array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

array2 = np.append(array, [5,6,7])
print(array2)

print(' ======================================= ')

array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

array1 = np.append(array, [[10,11,12]], axis=0) # Adicionando por linhas
array2 = np.append(array, [[10], [11], [12]], axis=1) # Adicionando por colunas

print(array,end='\n\n')

print(array1,end='\n\n')

print(array2,end='\n\n')

print(array.shape)
print(array1.shape)
print(array2.shape)

print(' ======================================= ')

array = np.array([1,2,3])
array1 = np.insert(array, 1,10)

print(array,end='\n\n')
print(array1, end='\n\n')

print(' ======================================= ')

array = np.array([[1,2,3],
                  [7,8,9],
                  [10,11,12]])

array1 = np.insert(array, 1, [4,5,6], axis=0) # Lembrar Utilização AXIS
print(array1)

print(' ======================================= ')

array1 = np.delete(array, 1, axis=0) # Lembrar Utilização AXIS
print(array1)

print(' ======================================= ')

array = np.array([1,2,3])
copy_array = array
copy_array[0] = 0
print(array,end='\n\n')

array = np.array([1,2,3])
copy_array = array.copy()
copy_array[0] = 0
print(array)

print(' ======================================= ')

# Alterando Dimensões

array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

array = array.reshape(9)
print(array)

print(' ======================================= ')

# array = np.array([i for i in range(0,27) if i % 2 == 0])

array = np.array([i for i in range(0,27)])
print(array,end='\n\n')

array = array.reshape(3,9)
print(array, end='\n\n')
array = array.reshape(9,3)
print(array, end='\n\n')
array = array.reshape(3,3,3)
print(array, end='\n\n')

print(' ======================================= ')

array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

array = array.flatten()
print(array)

# Operações sobre Arrays

array1 = np.array([1,2,3])
array2 = np.array([2,4,6])

print(array1 + array2)
print(array1 - array2)
print(array1 / array2)
print(array1 * array2)
print(array1 ** array2)
print(array1 // array2)

print(' ======================================= ')

array1 = np.array([1,1,1])
array2 = np.array([[2,4,6],[1,2,3]])
array3 = np.array([[2,4,6],[1,2,3],[3,4,5]])
print(array1 + array2)
print(array1 + array3)

print(' ======================================= ')

array1 = np.array([1,2,3])
print(array1 + 2)
print(array1 - 2)

print(' ======================================= ')

array1 = np.array([10,20,30,5])
array2 = np.array([20,40,10,5])

print(array1 > array2)
print(array1 == array2)
print(array1 != array2)

print(' ======================================= ')

array1 = np.array([10,20,30,5])
array2 = np.array([20,40,10,5])
array3 = np.array([10,20,30,5])
print(np.array_equal(array1,array2))
print(np.array_equal(array1,array3))

print(' ======================================= ')

array1 = np.array([10,20,30,5])
array2 = np.array([20,40,10,5])
array12 = np.concatenate((array1,array2),axis=0)
print(array12)

print(' ======================================= ')

array1 = np.array([[1,2,3],[4,5,6]])
array2 = np.array([[7,8,9],[10,11,12]])
array12 = np.concatenate((array1,array2),axis=0) 
print(array12)
array12 = np.concatenate((array1,array2),axis=1) 
print(array12)


array1 = np.array([1,2,3])
array2 = np.array([4,5,6])

array12r = np.vstack((array1,array2))
array12c = np.hstack((array1,array2))
print(array12r)
print(array12c)

print(' ======================================= ')

array1 = np.array([[1,2,3],[4,5,6]])
array2 = np.array([[7,8,9],[10,11,12]])
array12r = np.vstack((array1,array2))
array12c = np.hstack((array1,array2))
print(array12r)
print(array12c)

print(' ======================================= ')

import numpy as np
array = np.array([1,2,3,4,5,6])
print(np.split(array,1))
print(np.split(array,2))
print(np.split(array,3))

print(' ======================================= ')

array = np.array([[1,2,3,4],[4,5,6,7]])
print(np.split(array,2))

print(' ======================================= ')

array = np.array([1,2,3,4,5,6])
array1 = np.array_split(array,2)
array2 = np.array_split(array,3)
array3 = np.array_split(array,4)
print(array1)
print(array2)
print(array3)

print(' ======================================= ')

array = np.array([[1,2,3],[4,5,6]])
array1 = np.array_split(array,2)
array2 = np.array_split(array,3)
array3 = np.array_split(array,4)
print(array1)
print(array2)
print(array3)

print(' ======================================= ')

array = np.array([[1,2,3],[4,5,6],[7,8,9]])
array1 = np.hsplit(array,3)
print(array1)

print(' ======================================= ')

# Filtrando Elementos = Arrays
array = np.array([1,3,4,2,7,4])
array_find = np.where(array >= 4)
print(array_find,end='\n\n')

array = np.array([1,3,4,2,7,4])
array_find = np.where((array == 4) | (array == 7))
print(array_find,end='\n\n')

array = np.array([1,-1,-3,0,6,3,-78])
array_find = np.where((array > 0) & (array < 10))
print(array_find,end='\n\n')

array = np.array([1,3,4,2,7,4])
array_find = np.any(array == 1)
print(array_find,end='\n\n')

array = np.array([1,3,4,2,7,4])
array_find = np.any((array > 0) & (array < 10))
print(array_find,end='\n\n')

array = np.array([1,3,4,2,7,4])
array_find = np.all(array > 2)
print(array_find,end='\n\n')

array = np.array([1,0,1,1,1,0,0])
filter = array == 1
filter_array = array[filter]
print(filter_array,end='\n\n')

array = np.array([1,0,1,1,1,0,2])
filtered_array = np.array([i for i in array if i == 1])
print(filtered_array,end='\n\n')

array = np.array([i for i in range(0,27)])
filtered_array = np.array([i for i in array if i % 2 == 0])
print(filtered_array,end='\n\n')

print(' ======================================= ')

array = np.array([4,1,3,2])
print(np.sort(array, kind='quicksort'))

print(' ======================================= ')

array = np.array([[38,2,1],
                  [5,5,4]])

print(np.sort(array, axis=0),end='\n\n')
print(np.sort(array, axis=1))

print(' ======================================= ')

arr1 = np.array([1,2,3,4,5,6,18])
arr2 = np.array([1,2,3,4,5,6,3])

array1 = np.add(arr1, arr2)
array2 = np.subtract(arr1, arr2)
array3 = np.multiply(arr1,arr2)
array4 = np.divide(arr1, arr2)
array5 = np.floor_divide(arr1, arr2)

print(array1,end='\n\n')
print(array2,end='\n\n')
print(array3,end='\n\n')
print(array4,end='\n\n')
print(array5,end='\n\n')

print(' ======================================= ')

arr1 = np.array([[1,2,3],
                 [4,5,6],
                 [7,8,9]])

arr2 = np.array([[1,2,3],
                 [4,5,6],
                 [7,8,9]])

array1 = np.add(arr1, arr2)
array2 = np.subtract(arr1, arr2)
array3 = np.multiply(arr1,arr2)
array4 = np.divide(arr1, arr2)

print(array1,end='\n\n')
print(array2,end='\n\n')
print(array3,end='\n\n')
print(array4,end='\n\n')

print(' ================================= ')

arr1 = np.array([1,2])
arr2 = np.array([2,4])

array1 = np.power(arr1, arr2)
print(array1)

print(' ================================= ')

arr1 = np.array([2,2,100])
arr2 = np.array([2,3,31])

array1 = np.divmod(arr1, arr2)
print(array1)

print(' ================================= ')

arr1 = np.array([4,25,100])

array1 = np.sqrt(arr1)
print(array1)

print(' ================================= ')

arr1 = np.array([3.14159, 2.71])
array = np.around(arr1,2)
print(array)

print(' ================================= ')

arr1 = np.array([3.14159, 2.71])
array = np.floor(arr1)
print(array)

print(' ================================= ')

arr1 = np.array([3.14159, 2.71])
array = np.ceil(arr1)
print(array)

print(' ================================= ')

array = np.array([[1,2,3],[4,5,6]])
array_sum = np.sum(array)
print(array_sum)

print(' ================================= ')

array = np.array([[1,2,3],[4,5,6]])
array_sum = np.sum(array, axis = 1)
print(array_sum)

print(' ================================= ')

array = np.array([[1,2,3],[4,5,6]])
array_sum = np.cumsum(array)
print(array_sum)

print(' ================================= ')

array = np.array([[1,2,3],[4,5,6]])
array_sum = np.cumprod(array)
print(array_sum)

print(' ================================= ')

array = np.array([[1,2,3],[4,5,6]])
array1 = np.cumprod(array, axis =0)
array2 = np.cumprod(array, axis =1)
print(array1)
print(array2)

print(' ================================= ')

array = np.array([[1,2,3,4,5,6]])
print(np.amin(array))
print(np.amax(array))

print(' ================================= ')

array = np.array([[1,-2,-3,-4,5,6]])
print(np.abs(array))

print(' ================================= ')

array = np.array([[1,4,8],[4,3,6]])
print(array)
print(np.amin(array))
print(np.amin(array, axis = 1))
print(np.amin(array, axis = 0))

print(' ================================= ')

arr1 = np.array([1,2,3,4])
arr2 = np.array([3,4,5,6,7])
newarr = np.union1d(arr1,arr2)
print(newarr)

print(' ================================= ')

arr1 = np.array([1,2,3,4])
arr2 = np.array([3,4,5,6,7])
newarr = np.intersect1d(arr1,arr2)
print(newarr)

print(' ================================= ')

arr1 = np.array([1,2,2,3,4,3,5,5,5,4])
newarr = np.unique(arr1)
print(newarr)