#import binascii
import os
import numpy as np
import subprocess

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

def create_main_casesnam_file(cases_config):
    cases_folder = os.os.getcwd()
    
    with open(os.path.join(cases_folder, "cases.nam"), "w") as modify_casenam:
        modify_casenam.write("&casename")
        for key in cases_config:
            modify_casenam.write(f"{key} = {cases_config[key]}")
        modify_casenam.write("/")

def create_newcasenam_file(config, save_folder):
    filepath = os.path.join(save_folder, "case_opt.nam")
    with open(filepath, "w") as casenam:
        for namelist in config:
            if "ContainerIn" in namelist:
                casenam.write("&ContainerIn\n")
            elif "CB" in namelist:
                casenam.write("&CB\n")
            else:
                casenam.write(f"&{namelist}\n")
            for field in config[namelist]:
                casenam.write(f"    {field} = {config[namelist][field]}\n")
            casenam.write("/")
            
        casenam.close()
    pass

if __name__ == '__main__':
    header = {"version_first_bytes" : 1,
              "version_second_bytes" : 0,
              "units_32": "Pa dasdsaddddddddddasdsaewqweqsdasdqwdwqesad",
              "comment_1024" : "\nTest header's comment\n if works uhull!\n lets"}
    geom_filepath = "./geom.dat"
    loading_filepath = "./loading.dat"
    zones = {}
    
    # saveFolder = "./"
    
    enviromentIn = {
        "SPLdBFlag" : ".true.",
        "acousticPressureFlag" : ".true",
        "totalNoiseFlag" : ".true."  
    }
    
    enviromentConstants = {
        "rho" : "1.225",
        "c" : "340.0"
    }
    
    # observerIn = {
    #     "nt" : "289",
    #     "tmin" : "0.0",
    #     "tmax" : "1.0",
    #     "nbx" : "40",
    #     "nby" : "30",
    #     "nbz" : "10",
    #     "xMin" : "-2.5",
    #     "xMax" : "8.5",
        
    #     "fileName" : "path/" , 
    # }
    
    # Spherical distribution observer
    observerIn = {
        "nt" : "289",
        "tmin" : "0.0",
        "tmax" : "1.0",
        "radius" : "2.5", 
        "nbTheta" : "72",
        "nbPsi" : "36",
        "thetaMin" : "0",
        "thetaMax" : "360",
        "psiMin" : "-90",
        "psiMax" : "90",
        
        # "fileName" : saveFolder , 
    }
    # containerIn1 = {
    #     "dTau" : "2.7880699E-03",
    #     "nbBase" : "1",
    #     "nbContainer" : "1"
    # }
    
    containerIn2 = {
        "patchGeometryFile" : geom_filepath,
        "patchLoadingFile" : loading_filepath,
        "nbBase" : "1",
    }
    
    CB1 = {
        "Title" : "Rotor",
        "Rotation" : ".true.",
        "AxisType" : "TimeIndependent",
        "AngleType" : "KnownFunction",
        "Omega" : "62",
        "AxisValue" : "-0.28366218546322625, 0.0, 0.9589242746631385",
    }
    
    casenam_config = {
        "EnvironmentIn" : enviromentIn,
        "EnvironmentConstants" : enviromentConstants,
        "ObserverIn" : observerIn,    
        # "ContainerIn1" : containerIn1,
        
        "ContainerIn2" : containerIn2,
        
        "CB1" : CB1,
        
        
    }
    
    casesname_config = {
        "globalFolderName" : "/home/HT/ge92sos/master_thesis_gabriel_haga/04_Aeroacoustic/case1",
        "caseNameFile" : "case1.nam"
    }
    
    
    write_patch_file(header, zones, geom_filepath)
    
    create_main_casesnam_file(casesname_config)
    
    wopwop3 = "wopwop3_serial"
    
    subprocess.run(wopwop3)