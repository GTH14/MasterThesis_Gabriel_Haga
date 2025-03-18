import h5py
import numpy as np

file = h5py.File('sim_res_0001.h5', 'r')
comp_name = list(file['Components'])
atributes = []
for components in comp_name:
    try:
        atributes.append(list(file["Components"][components]))
    except:
        continue
dMom = []
print(list(file["Components"]["Comp001"]["Solution"]["dF"]))
#mesh = list(file["Components"]["Comp001"]["Geometry"]['rr'])
#dMom.append(list(file["Components"]["Comp001"]["Solution"]["dMom"]))
#pressure = list(file["Components"]["Comp001"]["Solution"]["Pres"])
#unkonwn = list(file["Components"]["Comp001"]["Solution"]["didou_dt"])  
#for index in range(len(atributes)):
#    for attr in atributes[index]:
#        if attr == "Geometry":
#            ee = list(file['Components'][comp_name[index]][attr]['ee'])
#            neigh = list(file['Components'][comp_name[index]][attr]['neigh'])
#            rr = list(file['Components'][comp_name[index]][attr]['rr'])
#        if attr == "Trailing_Edge":
#            e_te = list(file['Components'][comp_name[index]][attr]['e_te'])
#            i_te = list(file['Components'][comp_name[index]][attr]['i_te'])
#            ii_te = list(file['Components'][comp_name[index]][attr]['ii_te'])
#            rr_te = list(file['Components'][comp_name[index]][attr]['rr_te'])
##            
#np.savetxt(f"rr_from_DUST.dat", rr, fmt=['%.3f', '%.3f', '%.3f'])
#np.savetxt(f"ee_from_DUST.dat", ee, fmt=['%d', '%d', '%d', '%d'])
#np.savetxt(f"neigh_from_DUST.dat", neigh, fmt=['%d', '%d', '%d', '%d'])

def determine_pressure_dist(mesh_grid, name_prefix):
    pass