#  population of indian states

#find average population of indian states

# 1 using python list

population = [24100000, 7200000, 6800000, 12000000, 9000000, 11000000, 15000000, 8000000]

total=0
for pop in population:
    total= total + pop

average = total / len(population)
print("Average population of Indian states is:", average)

# 2 using numpy array
import numpy as np

population_np = np.array([24100000, 7200000, 6800000, 12000000, 9000000, 11000000, 15000000, 8000000])
average_np = np.mean(population_np)
print("Average population of Indian states (using NumPy) is:", average_np)


# python list vs numpy array

lis_data=[1,2,3,4,5]
print(lis_data)

array_data=np.array([1,2,3,4,5])
print(array_data)

# data type of numpy array

numpy_array = np.array([1, 2, 3, 4,5.0, 5,8,"manish"],dtype=str)
print(numpy_array.dtype)