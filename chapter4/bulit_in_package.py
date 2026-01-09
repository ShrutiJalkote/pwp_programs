import numpy as np
#a=np.array([0,1,2,3,4]) #create one dimensional array
a = np.array([[1, 2, 3], [4, 5, 6]])
print(a)                #print array a


print(type(a))          #type of array a

print(a.ndim)           #dimesions of array a

print(a.shape)          #shape(row,column) of array a

print(len(a))           #length of array a


#accessing the elements of array
print(a[0,1])

print(np.zeros((3,3),int))

print(np.ones((3,3),int))


#addition of two matrices
# Define two arrays
m1 = np.array([1, 2, 3])
m2 = np.array([4, 5, 6])
 
# Add the arrays element-wise
mat_sum = np.add(m1, m2)
 
# Print the result
print(mat_sum)


#MATRIX MULTIPLICATION
m3= np.array([[1, 0],
              [0, 1]])

m4 = np.array([[4, 1],
              [2, 2]])
print(np.matmul(m3, m4))



print("arange function",np.arange(start=1, stop=10, step=3))


arr = np.linspace(10, 20, 4)  
print("The array over the given range is ",arr)


