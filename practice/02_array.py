# Types of numpy arrays

# create a 1D numpy array FRom a list
import numpy as np
array_1d = np.array([1, 2, 3, 4, 5])
print(array_1d)

# shape: (rows,cols)
print("Shape of 1D array:", array_1d.shape) 

# create a 2D numpy array from a list of lists
array_2d = np.array([[1, 2, 3], [4, 5, 6]])
print(array_2d)
print("Shape of 2D array:", array_2d.shape)

#create a 3D numpy array from a list of lists of lists
array_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(array_3d)
print("Shape of 3D array:", array_3d.shape)

