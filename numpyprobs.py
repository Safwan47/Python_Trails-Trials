#numpy problem perimeter as 1, inside 0 with middle 9.
"""
import numpy as np
a=np.ones((5,5),dtype=np.int32)
print(a)
for i in range (1,4):
    for j in range(1,4):
        a[i,j]=0
print(a)
a[2,2]=9
print(a)
"""
#Another Method
'''
import numpy as np
a=np.ones((5,5),dtype=np.int32)
print(a)
b=np.zeros((3,3))
print(b)
b[1,1]=9
print(b)
a[1:4,1:4]=b #a[row,column]=b inserting B in A
print(a)
'''
