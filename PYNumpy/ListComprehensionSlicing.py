import numpy as np

array = np.array([i for i in range(0,10)])
print(array)

print(' ======================================= ')

array = np.array([
    [i for i in range(0,10)],
    [i for i in range(10, 20)],
    [i for i in range(20,30)]
    ])
print(array)

print(' ======================================= ')

# Slicing
array = np.array([1,2,3,4,5,6,7,8,9,10])
print(array[0])
print(array[2:4+1])

print(' ======================================= ')

array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

print(array, end= '\n\n')

print(array[2])
print(array[2][2])
print(array[2,2])
print(array[1:3])
print(array[2,1:3])

print(' ======================================= ')

array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

print(array, end= '\n\n')

print(array[1][0:3]) # 4 5 6
print(array[1, :]) # 4 5 6
print(array[2, :]) # 7 8 9
print(array[:, 2]) # 3 6 9

print(' ======================================= ')

array = np.array([[1,2,3,4,5,6,7,8,9],[10,11,12,13,14,15,16,17,18],
                  [19,20,21,22,23,24,25,26,27]]) 
print(array, end='\n\n')
print(array[1, ::2])