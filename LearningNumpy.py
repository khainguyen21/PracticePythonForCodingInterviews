import numpy as np

# # The Basics
# a = np.array([1,2,3])
# print(a)
#
# b = np.array([[9.0,8.0,7.0], [6.0,5.0,4.0]])
# print(b)
#
# # Get Dimension
# print(a.ndim)
#
# # Get Shape
# print(a.shape)
# print(b.shape)
#
# # Get Type
# print(a.dtype)
#
# # Get Size
# print(a.itemsize)


# Accessing/Changing specific elements, rows, columns, etc
a = np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
print(a)

# Get a specific element [r, c]
print(a[1, 5]) # row 2, column 6

# Get a specific row
print(a[0, :])

# Get a specific column
print(a[:, 2])

# Getting a little more fancy [startIndex:endIndex:stepSize]\
print(a[0, 1:6:2])

a[1,5] = 20
print(a)

a[:,2] = 5
print(a)

a[:,2] = [90,100]
print(a)

# 3-D example
b = np.array([[[1,2], [3,4]], [[5,6], [7,8]]])
print(b)

# Get a specific element (work outside in)
print(b[1,0,1])
print(b[:,0,1])

# replace
b[:,1,:] = [[9,9],[9,9]]

print(b)
