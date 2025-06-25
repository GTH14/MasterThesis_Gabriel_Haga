import numpy as np
geometry = np.fromfile("HART_Blade.dat", dtype='<i')
loading = np.fromfile("HART_Bladeloading.dat", dtype='<i')
for i in range(len(geometry)):
    print(geometry[i])
# print(loading)