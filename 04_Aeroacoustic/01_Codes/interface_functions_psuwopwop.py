#import binascii
import os
import numpy as np

def utf8len(s):
    return len(s.encode('utf-8'))
def write_patch_file(header, zones, filepath):
# Create the geometry file and write its header
# Inputs :
#   -header : dic
#   -filepath : str
# Outputs: 
#   -none
    magic_num = 42
    magic_num = magic_num.to_bytes(4, byteorder='little')

    with open(filepath, 'wb') as write_file_byte:
        write_file_byte.write(magic_num)
        for key in header:
            key_value = header[key]
            if "bytes" in key:
                key_value = key_value.to_bytes(4, byteorder='little')
                write_file_byte.write(key_value)
            else:
                num_bytes = key.split('_')
                diff = int(num_bytes[1]) - utf8len(key_value)
                if diff < 0:
                    key_value = key_value[0:-diff]
                    write_file_byte.write(key_value.encode('utf-8'))
                    print(f"{key} has more than the {num_bytes[1]} bytes allowed")
                    continue
                key_value += diff*' '
                write_file_byte.write(key_value.encode('utf-8'))
        write_file_byte.close()
                    
        
    # pass

def create_casenam_file(config, save_folder):
    filepath = os.path.join(save_folder, "case_opt.nam")
    with open(filepath, "w") as casenam:
        for namelist in config:
            if "ContainerIn" in namelist:
                casenam.write("ContainerIn\n")
            else:
                casenam.write(f"&{namelist}\n")
            for field in config[namelist]:
                casenam.write(f"    {field} = {config[namelist][field]}\n")
            casenam.write("/")
            
        casenam.close()
    pass

def config_Observer():
    
    pass
if __name__ == '__main__':
    header = {"version_first_bytes" : 1,
              "version_second_bytes" : 0,
              "units_32": "Pa dasdsaddddddddddasdsaewqweqsdasdqwdwqesad",
              "comment_1024" : "\nTest header's comment\n if works uhull!\n lets"}
    geom_filepath = "./geom.dat"
    loading_filepath = "./loading.dat"
    zones = {}
    
    casenam_config = {
        "EnvironmentIn" : {
            "SPLdBFlag" : ".true.",
            "acousticPressureFlag" : ".true",
            "totalNoiseFlag" : ".true."  
        },
        "EnvironmentConstants" : {
            "rho" : "1.225",
            "c" : "340.0"
        },
        
        "ObserverIn" : {
            "nt" : "289",
            "tmin" : "0.0",
            "tmax" : "1.0",
        },
        
        "ContainerIn1" : {
            "dTau" : "2.7880699E-03",
            "nbBase" : "1",
            "nbContainer" : "1"
        },
        
        "ContainerIn2" : {
            "patchGeometryFile" : geom_filepath,
            "patchLoadingFile" : loading_filepath
        },
        
        "CB" : {
            "Title" : "Rotor",
            "rotation" : ".true."
        },
        
        
    }
    write_patch_file(header, zones, geom_filepath)