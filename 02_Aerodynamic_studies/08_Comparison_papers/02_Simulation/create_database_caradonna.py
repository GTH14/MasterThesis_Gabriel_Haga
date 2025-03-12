import csv
## =============================================================================
## Data for pitch = 5deg rot = 2330RPM
## =============================================================================
## Define the data
#data_upper_50 = [
#    (0.00, -0.9690E+00),
#    (0.03,  0.5379E+00),
#    (0.12,  0.529E+00),
#    (0.26, -0.427E+00),
#    (0.47,  0.2782E+00),
#    (0.69,  0.1594E+00),
#    (0.83,  0.6022E-01)
#]
#
#data_lower_50 = [
#    (0.04,  0.8587E-01),
#    (0.20,  0.3456E+00),
#    (0.45,  0.2302E+00),
#    (0.69,  0.1115E+00),
#    (0.85,  0.3457E-01)
#]
#data_upper_68 = [
#    (0.02,  0.4756E+00),
#    (0.06,  0.6176E+00),
#    (0.10,  0.6491E+00),
#    (0.15,  0.6077E+00),
#    (0.19,  0.5663E+00),
#    (0.23,  0.5427E+00),
#    (0.29,  0.4933E+00),
#    (0.33,  0.4341E+00),
#    (0.39,  0.3475E+00),
#    (0.44,  0.3514E+00),
#    (0.52,  0.2824E+00),
#    (0.61,  0.2016E+00),
#    (0.73,  0.1345E+00),
#    (0.80,  0.6948E-01)
#]
#data_lower_68 = [
#        (0.00, -0.7093E+00),
#        (0.07, 0.1275E+00),
#        (0.18, 0.4190E+00),
#        (0.28, 0.3967E+00),
#        (0.38, 0.3410E+00),
#        (0.51, 0.2631E+00),
#        (0.57, 0.2123E+00),
#        (0.79, 0.2602E-01)
#        ]
#data_upper_80 = [
#    (0.00,  -0.3921E+00),
#    (0.01,  0.1829E+00),
#    (0.04,  0.8044E+00),
#    (0.07,  0.7185E+00),
#    (0.09,  0.7578E+00),
#    (0.13,  0.7491E+00),
#    (0.17,  0.7389E+00),
#    (0.21,  0.6617E+00),
#    (0.24,  0.6108E+00),
#    (0.30,  0.3677E+00),
#    (0.35,  0.4725E+00),
#    (0.42,  0.3968E+00),
#    (0.50,  0.3153E+00),
#    (0.56,  0.2600E+00),
#    (0.65,  0.1843E+00),
#    (0.76,  0.9407E-01),
#    (0.90, -0.4421E-01)
#]
#data_lower_80 = [
#        (0.01, -0.1999E+00),
#        (0.02, -0.8496E-01),
#        (0.11, 0.3706E+00),
#        (0.14, 0.4405E+00),
#        (0.24, 0.4273E+00),
#        (0.34, 0.3721E+00),
#        (0.57, 0.2192E+00),
#        (0.74, 0.1188E+00),
#        (0.90, -0.2092E-01)
#]
#
#data_upper_89 = [
#    (0.01, 0.1726E+00),
#    (0.03, 0.5751E+00),
#    (0.04, 0.6075E+00),
#    (0.06, 0.6777E+00),
#    (0.10, 0.8594E+00),
#    (0.13, 0.8685E+00),
#    (0.17, 0.8438E+00),
#    (0.21, 0.7231E+00),
#    (0.26, 0.4569E+00),
#    (0.30, 0.4492E+00),
#    (0.35, 0.3829E+00),
#    (0.42, 0.3297E+00),
#    (0.47, 0.2921E+00),
#    (0.52, 0.2271E+00),
#    (0.65, 0.1246E+00),
#    (0.73, 0.6486E-01),
#    (0.80, 0.3837E-01),
#    (0.87, -0.6627E-01)
#]
#data_lower_89 = [
#        (0.01, -0.4263E+00),
#        (0.04, -0.2654E-02),
#        (0.14, 0.3362E+00),
#        (0.28, 0.3349E+00),
#        (0.45, 0.2258E+00),
#        (0.57, 0.1466E+00),
#        (0.69, 0.7784E-01),
#        (0.79, 0.1241E-02),
#        (0.90, -0.9354E-01)
#]
#
#
#data_upper_96 = [
#        (0.00, -0.1131E+01),
#        (0.02, 0.4436E+00),
#        (0.07, 0.8651E+00),
#        (0.12, 0.9323E+00),
#        (0.15, 0.9311E+00),
#        (0.19, 0.7930E+00),
#        (0.23, 0.4351E+00),
#        (0.29, 0.3581E+00),
#        (0.33, 0.3275E+00),
#        (0.39, 0.2872E+00),
#        (0.44, 0.2677E+00),
#        (0.50, 0.2457E+00),
#        (0.61, 0.1675E+00),
#        (0.69, 0.1150E+00),
#        (0.76, 0.6486E-01),
#        (0.90, -0.6831E-01)
#        ]
#data_lower_96 = [
#        (0.00, -0.1010E+01),
#        (0.07, 0.1064E+00),
#        (0.16, 0.3434E+00),
#        (0.24, 0.3556E+00),
#        (0.39, 0.2555E+00),
#        (0.51, 0.1712E+00),
#        (0.63, 0.1247E+00),
#        (0.74, 0.7097E-01),
#        (0.85, 0.1721E-01)
#        ]
## Define the CSV file name
#csv_filename_upper_50 = "./database_caradonna/5deg_2330RPM_table_data_upper_50.csv"
#csv_filename_lower_50 = "./database_caradonna/5deg_2330RPM_table_data_lower_50.csv"
#csv_filename_upper_68 = "./database_caradonna/5deg_2330RPM_table_data_upper_68.csv"
#csv_filename_lower_68 = "./database_caradonna/5deg_2330RPM_table_data_lower_68.csv"
#csv_filename_upper_80 = "./database_caradonna/5deg_2330RPM_table_data_upper_80.csv"
#csv_filename_lower_80 = "./database_caradonna/5deg_2330RPM_table_data_lower_80.csv"
#csv_filename_upper_89 = "./database_caradonna/5deg_2330RPM_table_data_upper_89.csv"
#csv_filename_lower_89 = "./database_caradonna/5deg_2330RPM_table_data_lower_89.csv"
#csv_filename_upper_96 = "./database_caradonna/5deg_2330RPM_table_data_upper_96.csv"
#csv_filename_lower_96 = "./database_caradonna/5deg_2330RPM_table_data_lower_96.csv"
## Write data to CSV file
#with open(csv_filename_upper_50, mode="w", newline="") as file:
#    writer = csv.writer(file)
#    writer.writerow(["x/c", "r/R - 0.5"])  # Writing the header
#    writer.writerows(data_upper_50)  # Writing the data rows
#with open(csv_filename_lower_50, mode="w", newline="") as file:
#    writer = csv.writer(file)
#    writer.writerow(["x/c", "r/R - 0.5"])  # Writing the header
#    writer.writerows(data_lower_50)  # Writing the data rows
#    
#with open(csv_filename_upper_68, mode="w", newline="") as file:
#    writer = csv.writer(file)
#    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
#    writer.writerows(data_upper_68)  # Writing the data rows
#with open(csv_filename_lower_68, mode="w", newline="") as file:
#    writer = csv.writer(file)
#    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
#    writer.writerows(data_lower_68)  # Writing the data rows
#    
#with open(csv_filename_upper_80, mode="w", newline="") as file:
#    writer = csv.writer(file)
#    writer.writerow(["x/c", "r/R - 0.5"])  # Writing the header
#    writer.writerows(data_upper_80)  # Writing the data rows
#with open(csv_filename_lower_80, mode="w", newline="") as file:
#    writer = csv.writer(file)
#    writer.writerow(["x/c", "r/R - 0.5"])  # Writing the header
#    writer.writerows(data_lower_80)  # Writing the data rows
#    
#with open(csv_filename_upper_89, mode="w", newline="") as file:
#    writer = csv.writer(file)
#    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
#    writer.writerows(data_upper_89)  # Writing the data rows
#with open(csv_filename_lower_89, mode="w", newline="") as file:
#    writer = csv.writer(file)
#    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
#    writer.writerows(data_lower_89)  # Writing the data rows
#    
#with open(csv_filename_upper_96, mode="w", newline="") as file:
#    writer = csv.writer(file)
#    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
#    writer.writerows(data_upper_96)  # Writing the data rows
#with open(csv_filename_lower_96, mode="w", newline="") as file:
#    writer = csv.writer(file)
#    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
#    writer.writerows(data_lower_96)  # Writing the data rows
    
## =============================================================================
## Data for pitch = 12deg rot = 1250RPM
## =============================================================================
## Define the data
data_upper_50 = [
    (0.00, -0.3253E+00),
    (0.03,  0.1366E+01),
    (0.12,  0.8542E+00),
    (0.26,  0.5933E+00),
    (0.47,  0.3741E+00),
    (0.69,  0.2175E+00),
    (0.83,  0.1026E+00)
]

data_lower_50 = [
    (0.04, -0.3775E+00),
    (0.20,  0.8177E-01),
    (0.45,  0.7136E-01),
    (0.69,  0.5047E-01),
    (0.85,  0.1914E-01)
]
data_upper_68 = [
    (0.02, 0.1724E+01), (0.06, 0.1337E+01), (0.10, 0.1037E+01),
    (0.15, 0.8700E+00), (0.19, 0.7981E+00), (0.23, 0.7203E+00),
    (0.29, 0.6365E+00), (0.33, 0.5825E+00), (0.39, 0.4689E+00),
    (0.44, 0.4389E+00), (0.52, 0.3551E+00), (0.61, 0.3551E+00),
    (0.73, 0.1635E+00), (0.80, 0.9769E-01)
]
data_lower_68 = [
    (0.00, -0.9440E+00), (0.07, -0.7343E+00), (0.18, 0.2111E-01),
    (0.28, 0.8312E-01), (0.38, 0.9017E-01), (0.51, 0.1000E+00),
    (0.57, 0.7854E-01), (0.79, -0.4495E-03)
]
data_upper_80 = [
    (0.00, 0.1529E+01), (0.01, 0.2004E+01), (0.04, 0.1683E+01),
    (0.07, 0.1320E+01), (0.09, 0.1158E+01), (0.13,0.9952E+00),
    (0.17, 0.9285E+00), (0.21, 0.8242E+00), (0.24, 0.7367E+00), 
    (0.30, 0.6074E+00), (0.35, 0.5449E+00), (0.42, 0.4615E+00),
    (0.50, 0.3740E+00), (0.56, 0.3114E+00), (0.65, 0.2239E+00), 
    (0.76, 0.1280E+00), (0.90, -0.1375E-01)
]
data_lower_80 = [
    (0.01, -0.8518E+00), (0.02, -0.7058E+00), (0.11, -0.1430E+00),
    (0.14, -0.4711E-01), (0.24, 0.4462E-01), (0.34, 0.8630E-01),
    (0.57, 0.8213E-01), (0.74, 0.5712E-01), (0.90, -0.9588E-02)
]

data_upper_89 = [
    (0.01, 0.2208E+01), (0.03, 0.1854E+01), (0.04, 0.1642E+01), 
    (0.06, 0.1409E+01), (0.10, 0.1090E+01), (0.13, 0.9971E+00),
    (0.17, 0.8639E+00), (0.21, 0.7507E+00), (0.26, 0.6198E+00), 
    (0.30, 0.5597E+00), (0.35, 0.4677E+00), (0.42, 0.3970E+00), 
    (0.47, 0.3474E+00), (0.52, 0.2838E+00), (0.65, 0.1776E+00),
    (0.73, 0.1104E+00), (0.80, 0.5735E-01), (0.87, -0.6327E-02)
]
data_lower_89 = [
    (0.01, -0.9438E+00), (0.04, -0.5900E+00), (0.14, -0.1195E+00),
    (0.28, 0.2905E-01), (0.45, 0.5382E-01), (0.57, 0.4320E-01),
    (0.69, 0.2551E-01), (0.79, -0.2789E-02), (0.90, -0.4524E-01)
]

data_upper_96 = [
    (0.00, 0.3267E-01), (0.02, 0.1720E+01), (0.07, 0.1193E+01), 
    (0.12, 0.8616E+00), (0.15, 0.7754E+00), (0.19, 0.6637E+00), 
    (0.23, 0.5617E+00), (0.29, 0.4723E+00), (0.33, 0.4117E+00), 
    (0.39, 0.3575E+00), (0.44, 0.3256E+00), (0.50, 0.2937E+00), 
    (0.61, 0.2267E+00), (0.69, 0.1788E+00), (0.76, 0.1437E+00), 
    (0.90, 0.3207E-01)
]
data_lower_96 = [
    (0.00, -0.1021E+01), (0.07, -0.2902E+00), (0.16, -0.1599E-03), 
    (0.24, 0.6078E-01), (0.39, 0.7673E-01), (0.51, 0.7035E-01), 
    (0.63, 0.6078E-01), (0.74, 0.4802E-01), (0.85, 0.2568E-01)
]

# Define the CSV file name
csv_filename_upper_50 = "./database_caradonna/12deg_1250RPM_table_data_upper_50.csv"
csv_filename_lower_50 = "./database_caradonna/12deg_1250RPM_table_data_lower_50.csv"
csv_filename_upper_68 = "./database_caradonna/12deg_1250RPM_table_data_upper_68.csv"
csv_filename_lower_68 = "./database_caradonna/12deg_1250RPM_table_data_lower_68.csv"
csv_filename_upper_80 = "./database_caradonna/12deg_1250RPM_table_data_upper_80.csv"
csv_filename_lower_80 = "./database_caradonna/12deg_1250RPM_table_data_lower_80.csv"
csv_filename_upper_89 = "./database_caradonna/12deg_1250RPM_table_data_upper_89.csv"
csv_filename_lower_89 = "./database_caradonna/12deg_1250RPM_table_data_lower_89.csv"
csv_filename_upper_96 = "./database_caradonna/12deg_1250RPM_table_data_upper_96.csv"
csv_filename_lower_96 = "./database_caradonna/12deg_1250RPM_table_data_lower_96.csv"
# Write data to CSV file
with open(csv_filename_upper_50, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x/c", "r/R - 0.5"])  # Writing the header
    writer.writerows(data_upper_50)  # Writing the data rows
with open(csv_filename_lower_50, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x/c", "r/R - 0.5"])  # Writing the header
    writer.writerows(data_lower_50)  # Writing the data rows
    
with open(csv_filename_upper_68, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
    writer.writerows(data_upper_68)  # Writing the data rows
with open(csv_filename_lower_68, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
    writer.writerows(data_lower_68)  # Writing the data rows
    
with open(csv_filename_upper_80, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x/c", "r/R - 0.5"])  # Writing the header
    writer.writerows(data_upper_80)  # Writing the data rows
with open(csv_filename_lower_80, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x/c", "r/R - 0.5"])  # Writing the header
    writer.writerows(data_lower_80)  # Writing the data rows
    
with open(csv_filename_upper_89, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
    writer.writerows(data_upper_89)  # Writing the data rows
with open(csv_filename_lower_89, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
    writer.writerows(data_lower_89)  # Writing the data rows
    
with open(csv_filename_upper_96, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
    writer.writerows(data_upper_96)  # Writing the data rows
with open(csv_filename_lower_96, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["x/c", "r/R - 0.68"])  # Writing the header
    writer.writerows(data_lower_96)  # Writing the data rows
    
    
## =============================================================================
## Data for pitch = 5deg rot = 1750RPM
## =============================================================================
## Define the data
data_upper_50 = [
    [0.00, -0.9550E+00], [0.03, 0.5130E+00], [0.12, 0.5075E+00], 
    [0.26, 0.3975E+00], [0.47, 0.2546E+00], [0.69, 0.1446E+00], 
    [0.83, 0.4563E-01]
]

data_upper_68 = [
    [0.02, 0.4841E+00], [0.06, 0.5683E+00], [0.10, 0.5748E+00],
    [0.15, 0.5392E+00], [0.19, 0.5068E+00], [0.23, 0.4776E+00], 
    [0.29, 0.4420E+00], [0.33, 0.3999E+00], [0.39, 0.3092E+00],
    [0.44, 0.3156E+00], [0.52, 0.2541E+00], [0.61, 0.1828E+00],
    [0.73, 0.1245E+00], [0.80, 0.6621E-01]
]

data_upper_80 = [
    [0.00, -0.3041E+00], [0.01, 0.2658E+00], [0.04, 0.7135E+00], 
    [0.07, 0.6051E+00], [0.09, 0.6143E+00], [0.13, 0.5866E+00], 
    [0.17, 0.5797E+00], [0.21, 0.5266E+00], [0.24, 0.4804E+00], 
    [0.30, 0.3489E+00], [0.35, 0.3743E+00], [0.42, 0.3189E+00], 
    [0.50, 0.2612E+00], [0.56, 0.2197E+00], [0.65, 0.1620E+00],
    [0.76, 0.7663E-01], [0.90, -0.5489E-01]
]

data_upper_89 = [
    [0.01, 0.3985E+00], [0.03, 0.6421E+00], [0.04, 0.6461E+00], 
    [0.06, 0.6561E+00], [0.10, 0.6441E+00], [0.13, 0.6141E+00], 
    [0.17, 0.5802E+00], [0.21, 0.5243E+00], [0.26, 0.4345E+00], 
    [0.30, 0.3965E+00], [0.35, 0.3367E+00], [0.42, 0.2888E+00], 
    [0.47, 0.2568E+00], [0.52, 0.2049E+00], [0.65, 0.1191E+00], 
    [0.73, 0.7716E-01], [0.80, 0.1528E-01], [0.87, -0.4261E-01]
]

data_upper_96 = [
    [0.00, -0.9688E+00], [0.02, 0.6765E+00], [0.07, 0.7315E+00], 
    [0.12, 0.6125E+00], [0.15, 0.5759E+00], [0.19, 0.4972E+00], 
    [0.23, 0.3910E+00], [0.29, 0.3416E+00], [0.33, 0.3069E+00], 
    [0.39, 0.2593E+00], [0.44, 0.2337E+00], [0.50, 0.2099E+00], 
    [0.61, 0.1458E+00], [0.69, 0.1184E+00], [0.76, 0.6162E-01], 
    [0.90, -0.4819E-01]
]

data_lower_50 = [
    [0.04, 0.9412E-01], [0.20, 0.3095E+00], [0.45, 0.2051E+00], 
    [0.69, 0.1006E+00], [0.85, 0.2914E-01]
]

data_lower_68 = [
    [0.00, -0.6983E+00], [0.07, 0.1265E-01], [0.18, 0.3360E+00], 
    [0.28, 0.3147E+00], [0.38, 0.2664E+00], [0.51, 0.1987E+00], 
    [0.57, 0.1603E+00], [0.79, 0.1911E-01]
]

data_lower_80 = [
    [0.01, -0.2164E+00], [0.02, -0.9874E-01], [0.11, 0.2843E+00], 
    [0.14, 0.3305E+00], [0.24, 0.3166E+00], [0.34, 0.2820E+00], 
    [0.57, 0.1505E+00], [0.74, 0.7202E-01], [0.90, -0.3643E-01]
]

data_lower_89 = [
    [0.01, -0.4019E+00], [0.04, -0.1467E-01], [0.14, 0.2508E+00], 
    [0.28, 0.2508E+00], [0.45, 0.1770E+00], [0.57, 0.1131E+00], 
    [0.69, 0.6119E-01], [0.79, 0.3297E-02], [0.90, -0.7455E-01]
]

data_lower_96 = [
    [0.00, -0.9541E+00], [0.07, -0.8907E-01], [0.16, 0.2355E+00], 
    [0.24, 0.2483E+00], [0.39, 0.1897E+00], [0.51, 0.1403E-01], 
    [0.63, 0.9273E-01], [0.74, 0.5247E-01], [0.85, 0.1220E-01]
]


## =============================================================================
## Data for pitch = 12deg rot = 1750RPM
## =============================================================================
## Define the data

data_upper_50 = [
    [0.00, -0.4714E+00], [0.03, 0.1421E+01], [0.12, 0.8598E+00], 
    [0.26, 0.6068E+00], [0.47, 0.3922E+00], [0.69, 0.2217E+00], 
    [0.83, 0.8967E-01]
]

data_upper_68 = [
    [0.02, 0.1800E+01], [0.06, 0.1369E+01], [0.10, 0.1084E+01], 
    [0.15, 0.9085E+00], [0.19, 0.8242E+00], [0.23, 0.7334E+00],
    [0.29, 0.6556E+00], [0.33, 0.5810E+00], [0.39, 0.4655E+00],
    [0.44, 0.4350E+00], [0.52, 0.3605E+00], [0.61, 0.2664E+00], 
    [0.73, 0.1659E+00], [0.80, 0.1010E+00]
]

data_upper_80 = [
    [0.00, 0.1266E+01], [0.01, 0.2033E+01], [0.04, 0.1827E+01], 
    [0.07, 0.1342E+01], [0.09, 0.1224E+01], [0.13, 0.1069E+01], 
    [0.17, 0.9861E+00], [0.21, 0.8544E+00], [0.26, 0.7504E+00],
    [0.30, 0.5609E+00], [0.35, 0.5655E+00], [0.42, 0.4754E+00], 
    [0.50, 0.3737E+00], [0.56, 0.3136E+00], [0.65, 0.2212E+00], 
    [0.76, 0.1172E+00], [0.90, -0.2835E-01]
]

data_upper_89 = [
    [0.01, 0.2241E+01], [0.03, 0.2127E+01], [0.04, 0.1977E+01], 
    [0.06, 0.1611E+01], [0.10, 0.1153E+01], [0.13, 0.1017E+01], 
    [0.17, 0.9008E+00], [0.21, 0.7768E+00], [0.26, 0.6228E+00], 
    [0.30, 0.5529E+00], [0.35, 0.4649E+00], [0.42, 0.3949E+00], 
    [0.47, 0.3339E+00], [0.52, 0.2689E+00], [0.65, 0.1589E+00], 
    [0.73, 0.9292E-01], [0.80, 0.2693E-01], [0.87, -0.3906E-01]
]

data_upper_96 = [
    [0.00, -0.3209E+00], [0.02, 0.1907E+01], [0.07, 0.1326E+01], 
    [0.12, 0.8839E+00], [0.15, 0.8032E+00], [0.19, 0.6785E+00],
    [0.23, 0.5667E+00], [0.29, 0.4658E+00], [0.33, 0.4126E+00], 
    [0.39, 0.3539E+00], [0.44, 0.3191E+00],  [0.50, 0.2879E+00], 
    [0.61, 0.2201E+00], [0.69, 0.1724E+00], [0.76, 0.1339E+00], 
    [0.90, 0.1100E-01]
]

data_lower_50 = [
    [0.04, -0.3724E+00], [0.20, 0.6766E-01], [0.45, 0.8416E-01], 
    [0.69, 0.4565E-01], [0.85, 0.1264E-01]
]

data_lower_68 = [
    [0.00, -0.9950E+00], [0.07, -0.4314E+00], [0.18, 0.5412E-01], 
    [0.28, 0.1030E+00], [0.38, 0.1017E+00], [0.51, 0.9992E-01], 
    [0.57, 0.7635E-01], [0.79, -0.1028E-01]
]

data_lower_80 = [
    [0.01, -0.8556E+00], [0.02, -0.6985E+00], [0.11, -0.1439E+00], 
    [0.14, -0.3990E-01], [0.24, 0.6871E-01], [0.34, 0.1057E+00], 
    [0.57, 0.8257E-01], [0.74, 0.4791E-01], [0.90, -0.1448E-01]
]

data_lower_89 = [
    [0.01, -0.9729E+00], [0.04, -0.5970E+00], [0.14, -0.1210E-01], 
    [0.28, 0.2893E-01], [0.45, 0.5693E-01], [0.57, 0.3693E-01], 
    [0.69, 0.1293E-01], [0.79, -0.2106E-01], [0.90, -0.6905E-01]
]

data_lower_96 = [
    [0.00, -0.1104E+01], [0.07, -0.3008E+00], [0.16, 0.1828E-02], 
    [0.24, 0.6235E-01], [0.39, 0.8252E-01], [0.51, 0.6785E-01], 
    [0.63, 0.4768E-01], [0.74, 0.2567E-01], [0.85, 0.5497E-02]
]
