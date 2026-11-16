#spped testing list vs array
import time 

a = [ i for i in range(10000000)]

b = []

start = time.time()
for i in range(len(a)):
    b.append(i)

close = time.time()

print("total time:",close - start)

import numpy as np 

a2 = np.array ([ i for i in range(10000000)])

b2 = np.array ([])

start_1 = time.time()
for i in range(len(a2)):
    pass

close_1 = time.time()
print("total time of array:",close_1 - start_1)