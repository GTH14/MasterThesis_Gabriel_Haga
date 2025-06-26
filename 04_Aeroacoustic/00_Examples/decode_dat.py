import numpy as np
geometry = np.fromfile("./04_Aeroacoustic/00_Examples/HART_Blade.dat", dtype='<i')
loading = np.fromfile("./04_Aeroacoustic/00_Examples/HART_Bladeloading.dat", dtype='<i')
# for i in range(len(geometry)):
#     print(geometry[1])
print(geometry[2])
# print(loading)