# acting with files

import numpy as np

data = np.array([[1,2,3],[4,5,6]])

np.savetxt('data.txt',data,delimiter=',')

load = np.loadtxt('data.txt',delimiter=',')

print(load)