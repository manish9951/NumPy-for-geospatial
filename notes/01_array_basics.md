# ============================================================
# NUMPY - ARRAY BASICS (DAY 01)
# ============================================================

# 1. WHAT IS NUMPY?
# ------------------------------------------------------------
# NumPy stands for Numerical Python.
# It is a Python library used for numerical calculations
# and working with multidimensional arrays.


# 2. INSTALL AND IMPORT NUMPY
# ------------------------------------------------------------
# Installation (Run in terminal):
# pip install numpy

import numpy as np


# 3. DIFFERENCE BETWEEN PYTHON LIST AND NUMPY ARRAY
# ------------------------------------------------------------
# Python List:
my_list = [1, 2, 3, 4]
print("Python List:", my_list * 2)

# Output: [1, 2, 3, 4, 1, 2, 3, 4]


# NumPy Array:
my_array = np.array([1, 2, 3, 4])
print("NumPy Array:", my_array * 2)

# Output: [2 4 6 8]

# Difference:
# Python List: * performs repetition.
# NumPy Array: * performs element-wise multiplication.
# NumPy arrays are generally faster for numerical operations.


# 4. DATA TYPES IN NUMPY
# ------------------------------------------------------------
# Common NumPy data types:
#
# int      = Integer numbers (10, 20, 30)
# float    = Decimal numbers (10.5, 20.5)
# bool     = True / False
# str      = Text values ("Hello")
# complex  = Complex numbers (2+3j)
# uint     = Unsigned integers (non-negative integers)
#
# Common variants:
# int8, int16, int32, int64
# uint8, uint16, uint32, uint64
# float16, float32, float64
# complex64, complex128


# 5. CHECK DATA TYPE USING dtype
# ------------------------------------------------------------

int_arr = np.array([10, 20, 30])
float_arr = np.array([10.5, 20.5, 30.5])
string_arr = np.array(["Hello", "Python"])

print("Integer dtype:", int_arr.dtype)
print("Float dtype:", float_arr.dtype)
print("String dtype:", string_arr.dtype)


# 6. CHANGE DATA TYPE USING astype()
# ------------------------------------------------------------

# Integer to Float:
arr = np.array([10, 20, 30])
new_arr = arr.astype(float)

print("Integer to Float:", new_arr)
print("New dtype:", new_arr.dtype)

# Float to Integer:
arr = np.array([10.5, 20.8, 30.9])
new_arr = arr.astype(int)

print("Float to Integer:", new_arr)

# Note:
# astype(int) removes the decimal part.
# It does not round the values.


# 7. TYPE PROMOTION / TYPE COERCION
# ------------------------------------------------------------
# When different data types are present in one array,
# NumPy converts them into a common compatible data type.

# Example 1: Integer + Float
arr = np.array([10, 20.5, 30])

print("Integer + Float:", arr)
print("Data Type:", arr.dtype)

# Output: [10.  20.5 30. ]
# Float is selected because it can represent decimal values.

# Example 2: Integer + Float + String
arr = np.array([10, 20.5, "Hello"])

print("Integer + Float + String:", arr)
print("Data Type:", arr.dtype)

# Output: ['10' '20.5' 'Hello']
# All values are converted into strings.
# String can represent both numbers and text.


# 8. WHAT IS A NUMPY ARRAY?
# ------------------------------------------------------------
# A NumPy array is a data structure used to store elements
# in one or more dimensions.

arr = np.array([1, 2, 3, 4, 5])
print("NumPy Array:", arr)


# 9. TYPES OF NUMPY ARRAYS
# ------------------------------------------------------------

# A. 1D ARRAY (ONE DIMENSIONAL)
# A single sequence of elements.

arr_1d = np.array([10, 20, 30, 40])

print("\n1D Array:")
print(arr_1d)
print("Dimensions:", arr_1d.ndim)

# Output:
# [10 20 30 40]
# Dimensions: 1


# B. 2D ARRAY (TWO DIMENSIONAL)
# An array containing rows and columns.

arr_2d = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("\n2D Array:")
print(arr_2d)
print("Dimensions:", arr_2d.ndim)

# Output:
# [[10 20 30]
#  [40 50 60]]
# Dimensions: 2


# C. 3D ARRAY (THREE DIMENSIONAL)
# An array containing multiple 2D arrays (layers).

arr_3d = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

print("\n3D Array:")
print(arr_3d)
print("Dimensions:", arr_3d.ndim)

# Output:
# Dimensions: 3


# 10. SHAPE OF NUMPY ARRAY
# ------------------------------------------------------------
# The shape attribute returns the size of an array
# along each dimension.

# 1D Shape:
print("\n1D Shape:", arr_1d.shape)
# Output: (4,)

# 2D Shape:
print("2D Shape:", arr_2d.shape)
# Output: (2, 3)
# 2 Rows and 3 Columns.

# 3D Shape:
print("3D Shape:", arr_3d.shape)
# Output: (2, 2, 3)
# 2 Layers, 2 Rows, 3 Columns.


# ============================================================
# DAY 01 COMPLETED
# Topics:
# 1. NumPy Introduction
# 2. Python List vs NumPy Array
# 3. Installation and Import
# 4. NumPy Data Types
# 5. Checking Data Types (dtype)
# 6. Changing Data Types (astype)
# 7. Type Promotion / Type Coercion
# 8. Creating NumPy Arrays
# 9. 1D, 2D and 3D Arrays
# 10. Shape of Arrays
# ============================================================