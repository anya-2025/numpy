#reshaping

import numpy as np

arr= np.array([1,2,3,4,5,6])
reshape_arr=arr.reshape(2,3)
print(reshape_arr)

output:
[[1 2 3]
 [4 5 6]]

#converting multi-dimentional array into 1D array
# .ravel() -> views    (dono ka output same ayega but works different)
# .flatten() -> copy

import numpy as np

a=np.array([[1,2,3],[4,5,6]])

print("Using ravel function= ",a.ravel())
print("Using flatten function= ",a.flatten())

output:
Using ravel function=  [1 2 3 4 5 6]
Using flatten function=  [1 2 3 4 5 6]





