import numpy as np
geometry = np.fromfile("HART_Blade.dat", dtype='<i')
loading = np.fromfile("HART_Bladeloading.dat", dtype='<i')

print(geometry)
print(loading)