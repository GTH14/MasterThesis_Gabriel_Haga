import csv
import matplotlib.pyplot as plt
import numpy as np

import argparse

# Parse command-line arguments for window size
parser = argparse.ArgumentParser(description="Plot a graph with LaTeX-formatted titles and labels.")
parser.add_argument("--width", type=int, default=8, help="Width of the plot window (in inches)")
parser.add_argument("--height", type=int, default=6, help="Height of the plot window (in inches)")
parser.add_argument("--figwidth", type=int, default=800, help="Width of the figure window (in pixels)")
parser.add_argument("--figheight", type=int, default=600, help="Height of the figure window (in pixels)")
args = parser.parse_args()

# Enable LaTeX formatting in plots
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "Times",
    "font.size": 14
})

def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []

collective_pitch_angle = 12
rpm = 1750
rot_rate = rpm/60*2*np.pi
rho = 1.3
#rho = 1.3
P0 = 101325.0
# =============================================================================
# angle = 5deg rot = 1250RPM
# =============================================================================
#data_caradonna50_upper = np.array([[0.00, -0.9467],[0.03, 0.5042],[0.12, 0.4833], [0.26, 0.3894],
#                  [0.47, 0.2641], [0.69, 0.1388], [0.83, 0.0449]])
#data_caradonna50_lower = np.array([[0.04, 0.06577], [0.20, 0.2954], [0.45, 0.2014], [0.69, 0.09708], 
#                                   [0.85, 0.03446]])
#    
#data_caradonna68_upper = np.array([[0.02, 0.4849],[0.06, 0.5567],[0.10, 0.5627], 
#                                   [0.15, 0.5148],[0.19, 0.4909], [0.23, 0.4550],
#                                   [0.29, 0.4190], [0.33, 0.3891], [0.39, 0.3113], 
#                                   [0.44, 0.2933], [0.52, 0.2395], [0.61, 0.1736],
#                                   [0.73, 0.1257], [0.80, 0.06586]])
#data_caradonna68_lower = np.array([[0.00, -0.6884],[0.07, 0.08122],[0.18, 0.3123],
#                                   [0.28, 0.3011], [0.38, 0.2588], [0.51, 0.1996], 
#                                   [0.57, 0.1638],[0.79, 0.03248]])
#    
#data_caradonna80_upper = np.array([[0.0, -0.2270],[0.01, 0.3191],[0.04, 0.6859], 
#                                   [0.07, 0.5858],[0.09, 0.5984], [0.13, 0.5608],
#                                   [0.17, 0.5400], [0.21, 0.5025], [0.24, 0.4650], 
#                                   [0.30, 0.3983], [0.35, 0.3607], [0.42, 0.3149],
#                                   [0.50, 0.2565], [0.56, 0.2190], [0.65, 0.1606],
#                                   [0.76, 0.08561], [0.90, -0.03528]])
#data_caradonna80_lower = np.array([[0.01, -0.2104],[0.02, 0.09781],[0.11, 0.2649],
#                                   [0.14, 0.3066], [0.24, 0.2982], [0.34, 0.2690], 
#                                   [0.57, 0.1648], [0.74, 0.08144], [0.90, -0.02278]])
#
#data_caradonna89_upper = np.array([[0.01, 0.4569],[0.03, 0.6444],[0.04, 0.6267], 
#                                   [0.06, 0.6232],[0.10, 0.5949], [0.13, 0.5666],
#                                   [0.17, 0.5383], [0.21, 0.4923], [0.26, 0.4251], 
#                                   [0.30, 0.3791], [0.35, 0.3190], [0.42, 0.2836],
#                                   [0.47, 0.2553], [0.52, 0.2058], [0.65, 0.1245],
#                                   [0.73, 0.08202], [0.80, 0.03251], [0.87, -0.02055]])
#data_caradonna89_lower = np.array([[0.01, -0.3813],[0.04, -.009944],[0.14, 0.2306],
#                                   [0.28, 0.2341], [0.57, 0.1139], [0.69, 0.06788], 
#                                   [0.79, 0.01482],[0.90, -0.05238]])
#
#data_caradonna96_upper = np.array([[0.00, -0.8672],[0.02, 0.7181],[0.07, 0.6799], 
#                                   [0.12, 0.5682],[0.15, 0.5268], [0.19, 0.4693],
#                                   [0.23, 0.4024], [0.29, 0.3322], [0.33, 0.2971], 
#                                   [0.39, 0.2556], [0.44, 0.2365], [0.50, 0.2078],
#                                   [0.61, 0.1504], [0.69, 0.1089], [0.76, 0.07062],
#                                   [0.90, -0.02507]])
#data_caradonna96_lower = np.array([[0.00, -0.9214],[0.07, 0.07062],[0.16, 0.2110],
#                                   [0.24, 0.2301], [0.39, 0.1823], [0.63, 0.09933], 
#                                   [0.74, 0.06105],[0.85, 0.02596]])
#

# =============================================================================
# angle = 12deg rot = 1250RPM
# =============================================================================
#data_caradonna50_upper = np.array([
#    [0.00, -0.3253E+00], [0.03,  0.1366E+01], [0.12,  0.8542E+00],
#    [0.26,  0.5933E+00], [0.47,  0.3741E+00], [0.69,  0.2175E+00],
#    [0.83,  0.1026E+00]
#])
#
#data_caradonna50_lower = np.array([
#    [0.04, -0.3775E+00], [0.20,  0.8177E-01], [0.45,  0.7136E-01],
#    [0.69,  0.5047E-01], [0.85,  0.1914E-01]
#])
#
#data_caradonna68_upper = np.array([
#    [0.02, 0.1724E+01], [0.06, 0.1337E+01], [0.10, 0.1037E+01],
#    [0.15, 0.8700E+00], [0.19, 0.7981E+00], [0.23, 0.7203E+00],
#    [0.29, 0.6365E+00], [0.33, 0.5825E+00], [0.39, 0.4689E+00],
#    [0.44, 0.4389E+00], [0.52, 0.3551E+00], [0.61, 0.3551E+00],
#    [0.73, 0.1635E+00], [0.80, 0.9769E-01]
#])
#
#data_caradonna68_lower = np.array([
#    [0.00, -0.9440E+00], [0.07, -0.7343E+00], [0.18, 0.2111E-01],
#    [0.28, 0.8312E-01], [0.38, 0.9017E-01], [0.51, 0.1000E+00],
#    [0.57, 0.7854E-01], [0.79, -0.4495E-03]
#])
#
#data_caradonna80_upper = np.array([
#    [0.00, 0.1529E+01], [0.01, 0.2004E+01], [0.04, 0.1683E+01],
#    [0.07, 0.1320E+01], [0.09, 0.1158E+01], [0.13, 0.9952E+00],
#    [0.17, 0.9285E+00], [0.21, 0.8242E+00], [0.24, 0.7367E+00], 
#    [0.30, 0.6074E+00], [0.35, 0.5449E+00], [0.42, 0.4615E+00],
#    [0.50, 0.3740E+00], [0.56, 0.3114E+00], [0.65, 0.2239E+00], 
#    [0.76, 0.1280E+00], [0.90, -0.1375E-01]
#])
#
#data_caradonna80_lower = np.array([
#    [0.01, -0.8518E+00], [0.02, -0.7058E+00], [0.11, -0.1430E+00],
#    [0.14, -0.4711E-01], [0.24, 0.4462E-01], [0.34, 0.8630E-01],
#    [0.57, 0.8213E-01], [0.74, 0.5712E-01], [0.90, -0.9588E-02]
#])
#
#data_caradonna89_upper = np.array([
#    [0.01, 0.2208E+01], [0.03, 0.1854E+01], [0.04, 0.1642E+01], 
#    [0.06, 0.1409E+01], [0.10, 0.1090E+01], [0.13, 0.9971E+00],
#    [0.17, 0.8639E+00], [0.21, 0.7507E+00], [0.26, 0.6198E+00], 
#    [0.30, 0.5597E+00], [0.35, 0.4677E+00], [0.42, 0.3970E+00], 
#    [0.47, 0.3474E+00], [0.52, 0.2838E+00], [0.65, 0.1776E+00],
#    [0.73, 0.1104E+00], [0.80, 0.5735E-01], [0.87, -0.6327E-02]
#])
#
#data_caradonna89_lower = np.array([
#    [0.01, -0.9438E+00], [0.04, -0.5900E+00], [0.14, -0.1195E+00],
#    [0.28, 0.2905E-01], [0.45, 0.5382E-01], [0.57, 0.4320E-01],
#    [0.69, 0.2551E-01], [0.79, -0.2789E-02], [0.90, -0.4524E-01]
#])
#
#data_caradonna96_upper = np.array([
#    [0.00, 0.3267E-01], [0.02, 0.1720E+01], [0.07, 0.1193E+01], 
#    [0.12, 0.8616E+00], [0.15, 0.7754E+00], [0.19, 0.6637E+00], 
#    [0.23, 0.5617E+00], [0.29, 0.4723E+00], [0.33, 0.4117E+00], 
#    [0.39, 0.3575E+00], [0.44, 0.3256E+00], [0.50, 0.2937E+00], 
#    [0.61, 0.2267E+00], [0.69, 0.1788E+00], [0.76, 0.1437E+00], 
#    [0.90, 0.3207E-01]
#])
#
#data_caradonna96_lower = np.array([
#    [0.00, -0.1021E+01], [0.07, -0.2902E+00], [0.16, -0.1599E-03], 
#    [0.24, 0.6078E-01], [0.39, 0.7673E-01], [0.51, 0.7035E-01], 
#    [0.63, 0.6078E-01], [0.74, 0.4802E-01], [0.85, 0.2568E-01]
#])

# =============================================================================
# angle = 5deg rot = 1750RPM
# =============================================================================
# Define the data
#data_caradonna50_upper = np.array([
#    [0.00, -0.9550E+00], [0.03, 0.5130E+00], [0.12, 0.5075E+00], 
#    [0.26, 0.3975E+00], [0.47, 0.2546E+00], [0.69, 0.1446E+00], 
#    [0.83, 0.4563E-01]
#])
#
#data_caradonna68_upper = np.array([
#    [0.02, 0.4841E+00], [0.06, 0.5683E+00], [0.10, 0.5748E+00],
#    [0.15, 0.5392E+00], [0.19, 0.5068E+00], [0.23, 0.4776E+00], 
#    [0.29, 0.4420E+00], [0.33, 0.3999E+00], [0.39, 0.3092E+00],
#    [0.44, 0.3156E+00], [0.52, 0.2541E+00], [0.61, 0.1828E+00],
#    [0.73, 0.1245E+00], [0.80, 0.6621E-01]
#])
#
#data_caradonna80_upper = np.array([
#    [0.00, -0.3041E+00], [0.01, 0.2658E+00], [0.04, 0.7135E+00], 
#    [0.07, 0.6051E+00], [0.09, 0.6143E+00], [0.13, 0.5866E+00], 
#    [0.17, 0.5797E+00], [0.21, 0.5266E+00], [0.24, 0.4804E+00], 
#    [0.30, 0.3489E+00], [0.35, 0.3743E+00], [0.42, 0.3189E+00], 
#    [0.50, 0.2612E+00], [0.56, 0.2197E+00], [0.65, 0.1620E+00],
#    [0.76, 0.7663E-01], [0.90, -0.5489E-01]
#])
#
#data_caradonna89_upper = np.array([
#    [0.01, 0.3985E+00], [0.03, 0.6421E+00], [0.04, 0.6461E+00], 
#    [0.06, 0.6561E+00], [0.10, 0.6441E+00], [0.13, 0.6141E+00], 
#    [0.17, 0.5802E+00], [0.21, 0.5243E+00], [0.26, 0.4345E+00], 
#    [0.30, 0.3965E+00], [0.35, 0.3367E+00], [0.42, 0.2888E+00], 
#    [0.47, 0.2568E+00], [0.52, 0.2049E+00], [0.65, 0.1191E+00], 
#    [0.73, 0.7716E-01], [0.80, 0.1528E-01], [0.87, -0.4261E-01]
#])
#
#data_caradonna96_upper = np.array([
#    [0.00, -0.9688E+00], [0.02, 0.6765E+00], [0.07, 0.7315E+00], 
#    [0.12, 0.6125E+00], [0.15, 0.5759E+00], [0.19, 0.4972E+00], 
#    [0.23, 0.3910E+00], [0.29, 0.3416E+00], [0.33, 0.3069E+00], 
#    [0.39, 0.2593E+00], [0.44, 0.2337E+00], [0.50, 0.2099E+00], 
#    [0.61, 0.1458E+00], [0.69, 0.1184E+00], [0.76, 0.6162E-01], 
#    [0.90, -0.4819E-01]
#])
#
#data_caradonna50_lower = np.array([
#    [0.04, 0.9412E-01], [0.20, 0.3095E+00], [0.45, 0.2051E+00], 
#    [0.69, 0.1006E+00], [0.85, 0.2914E-01]
#])
#
#data_caradonna68_lower = np.array([
#    [0.00, -0.6983E+00], [0.07, 0.1265E-01], [0.18, 0.3360E+00], 
#    [0.28, 0.3147E+00], [0.38, 0.2664E+00], [0.51, 0.1987E+00], 
#    [0.57, 0.1603E+00], [0.79, 0.1911E-01]
#])
#
#data_caradonna80_lower = np.array([
#    [0.01, -0.2164E+00], [0.02, -0.9874E-01], [0.11, 0.2843E+00], 
#    [0.14, 0.3305E+00], [0.24, 0.3166E+00], [0.34, 0.2820E+00], 
#    [0.57, 0.1505E+00], [0.74, 0.7202E-01], [0.90, -0.3643E-01]
#])
#
#data_caradonna89_lower = np.array([
#    [0.01, -0.4019E+00], [0.04, -0.1467E-01], [0.14, 0.2508E+00], 
#    [0.28, 0.2508E+00], [0.45, 0.1770E+00], [0.57, 0.1131E+00], 
#    [0.69, 0.6119E-01], [0.79, 0.3297E-02], [0.90, -0.7455E-01]
#])
#
#data_caradonna96_lower = np.array([
#    [0.00, -0.9541E+00], [0.07, -0.8907E-01], [0.16, 0.2355E+00], 
#    [0.24, 0.2483E+00], [0.39, 0.1897E+00], [0.51, 0.1403E-01], 
#    [0.63, 0.9273E-01], [0.74, 0.5247E-01], [0.85, 0.1220E-01]
#])

## =============================================================================
## angle = 12deg rot = 1750RPM
## =============================================================================
#    
data_caradonna50_upper = np.array([
    [0.00, -0.4714E+00], [0.03, 0.1421E+01], [0.12, 0.8598E+00], 
    [0.26, 0.6068E+00], [0.47, 0.3922E+00], [0.69, 0.2217E+00], 
    [0.83, 0.8967E-01]
])

data_caradonna68_upper = np.array([
    [0.02, 0.1800E+01], [0.06, 0.1369E+01], [0.10, 0.1084E+01], 
    [0.15, 0.9085E+00], [0.19, 0.8242E+00], [0.23, 0.7334E+00],
    [0.29, 0.6556E+00], [0.33, 0.5810E+00], [0.39, 0.4655E+00],
    [0.44, 0.4350E+00], [0.52, 0.3605E+00], [0.61, 0.2664E+00], 
    [0.73, 0.1659E+00], [0.80, 0.1010E+00]
])

data_caradonna80_upper = np.array([
    [0.00, 0.1266E+01], [0.01, 0.2033E+01], [0.04, 0.1827E+01], 
    [0.07, 0.1342E+01], [0.09, 0.1224E+01], [0.13, 0.1069E+01], 
    [0.17, 0.9861E+00], [0.21, 0.8544E+00], [0.26, 0.7504E+00],
    [0.30, 0.5609E+00], [0.35, 0.5655E+00], [0.42, 0.4754E+00], 
    [0.50, 0.3737E+00], [0.56, 0.3136E+00], [0.65, 0.2212E+00], 
    [0.76, 0.1172E+00], [0.90, -0.2835E-01]
])

data_caradonna89_upper = np.array([
    [0.01, 0.2241E+01], [0.03, 0.2127E+01], [0.04, 0.1977E+01], 
    [0.06, 0.1611E+01], [0.10, 0.1153E+01], [0.13, 0.1017E+01], 
    [0.17, 0.9008E+00], [0.21, 0.7768E+00], [0.26, 0.6228E+00], 
    [0.30, 0.5529E+00], [0.35, 0.4649E+00], [0.42, 0.3949E+00], 
    [0.47, 0.3339E+00], [0.52, 0.2689E+00], [0.65, 0.1589E+00], 
    [0.73, 0.9292E-01], [0.80, 0.2693E-01], [0.87, -0.3906E-01]
])

data_caradonna96_upper = np.array([
    [0.00, -0.3209E+00], [0.02, 0.1907E+01], [0.07, 0.1326E+01], 
    [0.12, 0.8839E+00], [0.15, 0.8032E+00], [0.19, 0.6785E+00],
    [0.23, 0.5667E+00], [0.29, 0.4658E+00], [0.33, 0.4126E+00], 
    [0.39, 0.3539E+00], [0.44, 0.3191E+00],  [0.50, 0.2879E+00], 
    [0.61, 0.2201E+00], [0.69, 0.1724E+00], [0.76, 0.1339E+00], 
    [0.90, 0.1100E-01]
])

data_caradonna50_lower = np.array([
    [0.04, -0.3724E+00], [0.20, 0.6766E-01], [0.45, 0.8416E-01], 
    [0.69, 0.4565E-01], [0.85, 0.1264E-01]
])

data_caradonna68_lower = np.array([
    [0.00, -0.9950E+00], [0.07, -0.4314E+00], [0.18, 0.5412E-01], 
    [0.28, 0.1030E+00], [0.38, 0.1017E+00], [0.51, 0.9992E-01], 
    [0.57, 0.7635E-01], [0.79, -0.1028E-01]
])

data_caradonna80_lower = np.array([
    [0.01, -0.8556E+00], [0.02, -0.6985E+00], [0.11, -0.1439E+00], 
    [0.14, -0.3990E-01], [0.24, 0.6871E-01], [0.34, 0.1057E+00], 
    [0.57, 0.8257E-01], [0.74, 0.4791E-01], [0.90, -0.1448E-01]
])

data_caradonna89_lower = np.array([
    [0.01, -0.9729E+00], [0.04, -0.5970E+00], [0.14, -0.1210E-01], 
    [0.28, 0.2893E-01], [0.45, 0.5693E-01], [0.57, 0.3693E-01], 
    [0.69, 0.1293E-01], [0.79, -0.2106E-01], [0.90, -0.6905E-01]
])

data_caradonna96_lower = np.array([
    [0.00, -0.1104E+01], [0.07, -0.3008E+00], [0.16, 0.1828E-02], 
    [0.24, 0.6235E-01], [0.39, 0.8252E-01], [0.51, 0.6785E-01], 
    [0.63, 0.4768E-01], [0.74, 0.2567E-01], [0.85, 0.5497E-02]
])

data_caradonna_upper = (data_caradonna50_upper, data_caradonna68_upper, 
                        data_caradonna80_upper, data_caradonna89_upper, data_caradonna96_upper)
data_caradonna_lower = (data_caradonna50_lower, data_caradonna68_lower, 
                        data_caradonna80_lower, data_caradonna89_lower, data_caradonna96_lower)
pos_radius_vector = [0.5715, 0.77724,  0.9144, 1.01727, 1.09728]
pos_radius_normalized = [0.50, 0.68, 0.80, 0.89, 0.96]
folder_std = "/home/HT/ge92sos/master_thesis_gabriel_haga/02_Aerodynamic_studies/08_Comparison_papers/02_Simulation/new_data_results/"

file_name_std = folder_std + f"v2_Pressure_dist_{collective_pitch_angle}deg_{rpm}RPM_pos_"
save_dir = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/Caradonna_Tung_plots/"

zeta = np.linspace(np.pi, 2*np.pi, 30)
chord_dist_interp = 1/2*(1 + np.cos(zeta))
cl = []

for index in range(len(pos_radius_vector)):
    radius = pos_radius_vector[index]
    current_file_name = file_name_std+str(pos_radius_vector[index])+".csv"
    with open(current_file_name, newline='') as csvfile:
        file = csv.reader(csvfile,delimiter=',')
        pressure = []
        chords = []
        for line in file:
            pressure.append(tryFloat(line[1][:12]))
            chords.append(tryFloat(line[0]))
        pressure = np.concatenate((np.array([pressure[1]]), np.array(pressure[1:])))
        chord =  np.concatenate(([chords[1]], np.array(chords[1:])))
        chord_min = np.min(chord)
        chord_length = np.max(chord)-chord_min
        chord -= chord_min
        chord /= chord_length
        chord = 1-chord
        cp = (pressure-P0)/(1/2*rho*(radius*rot_rate)**2)
        
        index_upper = np.arange(1, len(chord), 2)
        index_lower = np.arange(0, len(chord), 2)
        
        chord_upper = np.flip(chord[index_upper])
        chord_lower = np.flip(chord[index_lower])
        
        cp_upper = np.flip(cp[index_upper])
        cp_lower = np.flip(cp[index_lower])
        
        
        cp_lower_interp = np.interp(chord_dist_interp, chord_lower, cp_lower) 
        cp_upper_interp = np.interp(chord_dist_interp, chord_upper, cp_upper) 
        
        diff_cp = cp_lower_interp - cp_upper_interp
#        print(diff_cp)
        diff_chord = np.diff(chord_dist_interp)
        trapezoid_areas = diff_chord*(diff_cp[:-1] + diff_cp[1:])/2
#        print(trapezoid_areas)
#        print(np.sum(trapezoid_areas))
        cl.append(np.sum(trapezoid_areas)*np.cos(12*np.pi/180))
    #    pressure = (np.array(pressure)-101325)/((np.max(pressure)-101325))
    #    zeta = np.linspace(0, 2*np.pi, len(pressure)+1)
    #    chord = 1/2*(1+np.cos(zeta))
    #    chord = chord[1:]
    ##   
        fig, ax = plt.subplots(figsize=(args.width, args.height))
        fig.canvas.manager.window.wm_geometry(f"{args.figwidth}x{args.figheight}")
        ax.plot(chord_upper, cp_upper, label=r"DUST", color='blue')
        ax.plot(chord_lower, cp_lower, color='blue')
        ax.scatter(data_caradonna_upper[index][:,0], -data_caradonna_upper[index][:, 1], label=r"Experimental", color='red')
        ax.scatter(data_caradonna_lower[index][:,0], -data_caradonna_lower[index][:, 1], color='red')
        fig.gca().invert_yaxis()
        ax.set_title(r"Plot of $C_p$ distributions at"+f" {pos_radius_normalized[index]} r/R")
        ax.set_xlabel(r"$x/C$ [-]")
        ax.set_ylabel(r"$C_p$ [-]")
        ax.legend()
        ax.grid(True)
        plt.show()
        
        fig_name = f"plot_{collective_pitch_angle}deg_{rpm}RPM@{int(100*pos_radius_normalized[index])}_final.pdf"
        plt.savefig(save_dir+fig_name)
        # plt.figure(index)
        # plt.scatter(chord, cp)
        # plt.scatter(data_caradonna[:,0], -data_caradonna[:, 1])
        # plt.gca().invert_yaxis()
        
        
        # plt.figure(index+len(pos_radius_vector)+1)
    #    plt.plot(chord_caradonna_upper, err_upper)
    #    plt.plot(chord_caradonna_lower, err_lower)
#         plt.scatter(chord_caradonna_upper, cp_interp_upper)
#         plt.scatter(chord_caradonna_lower, cp_interp_lower)
#         plt.scatter(chord_caradonna_upper, -data_caradonna[0:7,1])
#         plt.scatter(chord_caradonna_lower, -data_caradonna[7:,1])
    #    plt.gca().invert_yaxis()
    #    plt.Axes.set_ylim([-1, 1.5])
    #    plt.gca().invert_yaxis()
    #    plt.axis('equal')
    
# plt.show()
