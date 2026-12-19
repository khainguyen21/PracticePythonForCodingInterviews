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


# # Accessing/Changing specific elements, rows, columns, etc
# a = np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
# print(a)
#
# # Get a specific element [r, c]
# print(a[1, 5]) # row 2, column 6
#
# # Get a specific row
# print(a[0, :])
#
# # Get a specific column
# print(a[:, 2])
#
# # Getting a little more fancy [startIndex:endIndex:stepSize]\
# print(a[0, 1:6:2])
#
# a[1,5] = 20
# print(a)
#
# a[:,2] = 5
# print(a)
#
# a[:,2] = [90,100]
# print(a)
#
# # 3-D example
# b = np.array([[[1,2], [3,4]], [[5,6], [7,8]]])
# print(b)
#
# # Get a specific element (work outside in)
# print(b[1,0,1])
# print(b[:,0,1])
#
# # replace
# b[:,1,:] = [[9,9],[9,9]]
# print(b)


# # Initializing Different Types of Arrays
#
# # All 0s matrix (2x3)
# print(np.zeros((2,3)))
#
# # All 1s matrix (3x3)
# print(np.ones((3,3), dtype='int32'))
#
# # Any other number beside 0s and 1s
# print(np.full((2,2), 68))
#
# # Any other number (full_like) (2x7)
# a = np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
# print(np.full_like(a, 67))
#
# # Random decimal numbers for 4x2 matrix
# print(np.random.rand(4,2))
#
# # Random Integer values between 7 and 11 (exclusive) for 3x3 matrix
# print(np.random.randint(7,11,size=(3,3)))
#
# # The identity matrix
# print(np.identity(5))
#
# # Repeat an array
# arr = np.array([[1,2,3]])
# r1 = np.repeat(arr,3, axis=0)
# print(r1)
#
# # Problem 1:
# c = np.ones((5,5),dtype='int32')
# print(c)
#
# print()
#
# d = np.zeros((3,3))
# d[1,1] = 9
# print(d)
#
# print()
#
# c[1:4,1:4] = d
# print(c)
#
# # Be careful when copying arrays !!!
# a = np.array([1,2,3])
# b = a.copy()
# b[0] = 100
#
# print(b)
# print(a)

# Mathematics
# a = np.array([1,2,3,4])
# print(a)
#
# print(a + 2)
# print(a - 2)
# print(a * 2)
# print(a / 2)
#
# b = np.array([1,0,1,0])
# print(a + b)
#
# print(a**2)
#
# # Take the sin
# print(np.cos(a))
# print(np.sin(a))

# Linear Algebra
# a = np.ones((2,3))
# print(a)
#
# b = np.full((3,2),2)
# print(b)
#
# print(np.matmul(a,b))
#
# c = np.identity(2)
# print(c)
#
# d = np.array([[1,2],[3,4]])
# print(d)
#
# print(np.linalg.det(c))
# print(np.linalg.det(d))

# Statistic
# stats = np.array([[1,2,3],[4,5,6]])
# print(stats)
#
# # Min of the whole matrix
# # stats = [[1, 2, 3],
# #          [4, 5, 6]]
# #           ↘  ↓  ↙
# # min:        1
# print(np.min(stats))
#
# # Min of each column
# # stats = [[1, 2, 3],
# #          [4, 5, 6]]
# #           ↓  ↓  ↓
# # min:     [1, 2, 3]
# print(np.min(stats,axis=0))
#
# # Min of each row
# # stats = [[1, 2, 3],  →  1
# #          [4, 5, 6]]  →  4
# #
# # min:     [1, 4]
# print(np.min(stats,axis=1))
#
# # Same thing with max
# print(np.max(stats, axis=1))
#
# # Sum each row
# print(np.sum(stats, axis=1))
#
# # Sum each column
# print(np.sum(stats, axis=0))

# Reorganizing Arrays
before = np.array([[1,2,3,4], [5,6,7,8]])
print(before)
print(before.shape)

after = before.reshape((4,2))
print(after)

# Vertically stacking vectors
v1 = np.array([1,2,3,4])
v2 = np.array([5,6,7,8])

print(np.vstack([v1,v2,v2,v1]))

# Horizontal stacking vectors
h1 = np.ones((2,4), dtype='int32')
h2 = np.zeros((2,2), dtype='int32')

print(h1)
print(h2)

print(np.hstack([h1,h2]))
print(np.hstack([h2,h1]))
print(np.hstack([h1,h2,h1,h2]))