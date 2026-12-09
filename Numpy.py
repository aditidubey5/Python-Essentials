#1.	Generate a Random Number using random (), randint(), sample()[import random]
import random
r = random.random()
print(r)
r1 = random.randint(1, 11)
print(r1)
r2 =random.sample(range(1,11), 5)
print(r2)

#2.	Create a 1D array by reading elements from user
import numpy as np
ar1 = list(map(int, input("Enter elements:").split()))
print(ar1)

#3.	Create a 2D array by reading elements from user
rows = int(input("Enter number of rows:"))
matrix = []
for i in range(rows):
    row = list(map(int, input(f"Enter row {i+1}:").split()))
    matrix.append(row)
ar2 = np.array(matrix)
print(ar2)

#4.	Create 2D array of size mXn with random number between p & q.
import numpy as np
m = int(input("Enter number of rows:"))
n = int(input("Enter number of columns:"))
p = int(input("Enter lower bound:"))
q = int(input("Enter upper bound:"))

arr = np.random.randint(p, q+1, size=m*n).reshape(m,n)
print(arr)

#5.	Display shape, size, dimension etc of above array
print(arr.shape)
print(arr.size)
print(arr.ndim)
print(arr.itemsize)

#6.	Reshape the 2D array in dimension (pXq)
p1 = int(input("Enter number of rows:"))
q1 = int(input("Enter number of cols:"))
arr = arr.reshape(p1, q1)
print(arr)

#7.	Perform slicing on 1D & 2D array
import numpy as np
a1 = np.array([1, 2, 13, 11, 10])
a2 = np.array([[7, 5, 9, 12], 
      [5, 10, 3, 6]])
print(a1[1:4])
print(a2[0:2, 1:3]) #row, col splitting

#8.	Sorting operation on 1D array.
a1 = np.sort(a1)
print(a1)

#9.	Write a Python program to sort a given array of shape 2 along the first axis, 
# last axis and on the flattened array
s = []
for i in range(2):
    s1 = list(map(int, input(f"Enter element{i+1}: ").split()))
    s.append(s1)
s = np.array(s)
print(s)
print(np.sort(s, axis=0))
print(np.sort(s, axis=1))
print(np.sort(s, axis=None))

#10.	Apply NumPy to perform following operations on the 2D arrays
import numpy as np
d = np.array([[3, 6, 10],
     [5, 9, 25]])
c = np.array([[18, 5, 38],
     [7, 15, 2]])
#a.	Addition
print("Addition:", np.add(c, d))
#b.	Multiplication
print("Multiplication:", np.multiply(c, d))
#c.	Transpose
print("Transpose of c:", np.transpose(c))
print("Transpose of d:", np.transpose(d))
#d.	Inverse 
print("Inverse of c:", np.linalg.pinv(c))
print("Inverse of d:", np.linalg.pinv(d))
#e.	Multiply 2D array by scalar
print("Multiplying c:", np.multiply(c, 5))
print("Multiplying d:", np.multiply(d, 5))

#Write a Python program using NumPy to create a 2-D array of size 3 × 3.

#Perform the following operations:
#1. Display the array.
#2. Display the sum of all elements.
#3. Find the sum of each row and each column.
#4. Find the maximum and minimum elements.
#5. Display the transpose of the array.
#6. Multiply every element of the array by 2.

import numpy as np
ar = np.random.randint(1, 19, size=3*3).reshape(3, 3)
ar = np.array(ar)
print(ar)
print("Sum:", ar.sum())
print("Sum of rows:", ar.sum(axis=1))
print("Sum of coloumns:", ar.sum(axis=0))
print("Max:", ar.max())
print("Min:", ar.min())
print("Transpose:", ar.transpose())
print("Multipley:", np.multiply(ar, 2))