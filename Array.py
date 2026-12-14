#Array
#Using a Python List (No import required)
arr = [10, 20, 30, 40, 50]

print(arr)
print(type(arr))

#Using Python Array (Import required)
import array

arr = array.array('i', [10, 20, 30, 40, 50])

print(arr)
print(type(arr))

#Using NumPy Array (Import required)
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print(arr)
print(type(arr))