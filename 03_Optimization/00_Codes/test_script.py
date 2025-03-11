import numpy as np
from scipy.signal import find_peaks
from scipy.signal import welch as periodogram
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import openmdao.api as om
from scipy.fft import fft, fftfreq
def tryFloat(text):
    """Returns only the float(text) and remove the char elements."""
    try:
        return float(text)
    except:
        return
    
## =============================================================================
##     Aeroacoustic outputs test
## =============================================================================
#file_path = "/home/HT/ge92sos/Results/Test/dust_post_out/post_dat_acoustic-"
#average_SPL = np.zeros((101,1))
#counter = 0
#for timestep in range(1, 102):
#    data = open(file_path+str(timestep)+".dat", "r")
#    data = data.read().splitlines(True)
#    ambient_pressure = list(map(tryFloat, data[2].strip().split()))
#    ambient_pressure = ambient_pressure[2]
#    area_list = np.zeros((len(data[4:]),1))
#    acoustic_pressure_list = np.zeros((len(data[4:]),1))
#    positions_list = np.zeros((len(data[4:]), 3))
##    SPL_list = np.zeros((len(data[4:]),1))
#    pressure0 = 20e-6
#    for index, line in enumerate(data[4:]):
#        line_float = list(map(tryFloat, line.strip().split()))
#        
##        acoustic_pressure = line_float[8] - ambient_pressure
#        acoustic_pressure_list[index] = np.abs(line_float[8] - ambient_pressure)
#        area_list[index] = line_float[6]
#        positions_list[index,:] = line_float[:3]
##        if acoustic_pressure != 0:
##            SPL_list[index] = 20*np.log10(np.abs(acoustic_pressure/pressure0))
##        else:
##            SPL_list[index] = 0
##    if timestep<5:
##        ax = plt.figure(timestep).add_subplot(projection='3d')
##        ax.scatter(positions_list[:,0], positions_list[:,1], positions_list[:,2])
#    average_SPL[counter] = 20*np.log10(np.matmul(np.transpose(area_list), 
#               acoustic_pressure_list)/np.sum(area_list)/pressure0)
##    average_SPL[counter] = np.mean(SPL_list)
#    counter += 1
#    
# =============================================================================
#  Vibration analysis development
# =============================================================================
#file_path = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/Chord_results/dust_post_out6/post_dat_loads_base_6.dat"
#data = open(file_path, 'r')
#data = data.read().splitlines(True)
#loads = np.zeros((len(data[50:-50]), 6))    
#t0 = list(map(tryFloat, data[4].strip().split()))[0]
#t1 = list(map(tryFloat, data[5].strip().split()))[0]
#
#time_list = np.arange(list(map(tryFloat, data[50].strip().split()))[0], list(map(tryFloat, data[-50].strip().split()))[0], t1-t0)
#fs = 1/(t1-t0)
#for index, line in enumerate(data[50:-50]):
#    line_float = list(map(tryFloat, line.strip().split()))
#    loads[index, :] = line_float[1:7]
#
#frequencies_fx, PSD_fx = periodogram(loads[:, 0] - np.linspace(loads[0, 0], 
#                                     loads[-1, 0], len(loads[:, 0])), fs, nfft = 2000)
#frequencies_fy, PSD_fy = periodogram(loads[:, 1] - np.linspace(loads[0, 1], 
#                                     loads[-1, 1], len(loads[:, 1])) , fs, nfft = 2000)
#frequencies_fz, PSD_fz = periodogram(loads[:, 2] - np.linspace(loads[0, 2], 
#                                     loads[-1, 2], len(loads[:, 0])), fs, nfft = 2000)
#frequencies_mx, PSD_mx = periodogram(loads[:, 3] - np.linspace(loads[0, 3],
#                                     loads[-1, 3], len(loads[:, 0])), fs, nfft = 2000)
#frequencies_my, PSD_my = periodogram(loads[:, 4] - np.linspace(loads[0, 4], 
#                                     loads[-1, 4], len(loads[:, 4])), fs, nfft = 2000)
#frequencies_mz, PSD_mz = periodogram(loads[:, 5] - np.linspace(loads[0, 5], 
#                                     loads[-1, 5], len(loads[:, 0])), fs, nfft = 2000)

#plt.figure(1)
#plt.plot(time_list, loads[:, 0])
#plt.figure(2)
#plt.plot(time_list, loads[:, 1])
#plt.figure(3)
#plt.plot(time_list, loads[:, 2])
#plt.figure(4)
#plt.plot(time_list, loads[:, 3])
#plt.figure(5)
#plt.plot(time_list, loads[:, 4])
#plt.figure(6)
#plt.plot(time_list, loads[:, 5])


#peak_fz = max(PSD_fz)
#peak_mz = max(PSD_mz)
#peak_fz = np.sort(PSD_fz)[-2::]
#peak_mz = np.sort(PSD_mz)[-2::]
#index_peak_fz = find_peaks(PSD_fz)[0][0:9]
#peak_fz = PSD_fz[index_peak_fz]
#peak_frequency_fz1 = frequencies_fz[index_peak_fz]
#index_peak_mz = find_peaks(PSD_mz)[0][0:9]
#peak_mz = PSD_mz[index_peak_mz]
#peak_frequency_mz1 = frequencies_mz[index_peak_mz]
#peak_frequency_fz1 = frequencies_fz[np.where(PSD_fz == peak_fz[1])[0][0]]
#peak_frequency_mz1 = frequencies_mz[np.where(PSD_mz == peak_mz[1])[0][0]]

# =============================================================================
#  Vibration analysis development 1
# =============================================================================
#file_path = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/Chord_results/dust_post_out5/post_dat_loads_base_5.dat"
#data = open(file_path, 'r')
#data = data.read().splitlines(True)
#loads3 = np.zeros((len(data[50:-50]), 6))
#t0 = list(map(tryFloat, data[4].strip().split()))[0]
#t1 = list(map(tryFloat, data[5].strip().split()))[0]
#fs = 1/(t1-t0)
#for index, line in enumerate(data[50:-50]):
#    line_float = list(map(tryFloat, line.strip().split()))
#    loads3[index, :] = line_float[1:7]
#
#
#frequencies_fx3, PSD_fx3 = periodogram(loads3[:, 0], fs)
#frequencies_fy3, PSD_fy3 = periodogram(loads3[:, 1], fs)
#frequencies_fz3, PSD_fz3 = periodogram(loads3[:, 2], fs)
#frequencies_mx3, PSD_mx3 = periodogram(loads3[:, 3], fs)
#frequencies_my3, PSD_my3 = periodogram(loads3[:, 4], fs)
#frequencies_mz3, PSD_mz3 = periodogram(loads3[:, 5], fs)
#
#plt.figure(1+6)
#plt.plot(frequencies_fx, PSD_fx)
#plt.plot(frequencies_fx3, PSD_fx3)
#plt.figure(2+6)
#plt.plot(frequencies_fy, PSD_fy)
#plt.plot(frequencies_fy3, PSD_fy3)
#plt.figure(3+6)
#plt.plot(frequencies_fz, PSD_fz)
#plt.plot(frequencies_fz3, PSD_fz3)
#plt.figure(4+6)
#plt.plot(frequencies_mx, PSD_mx)
#plt.plot(frequencies_mx3, PSD_mx3)
#plt.figure(5+6)
#plt.plot(frequencies_my, PSD_my)
#plt.plot(frequencies_my3, PSD_my3)
#plt.figure(6+6)
#plt.plot(frequencies_mz, PSD_mz)
#plt.plot(frequencies_mz3, PSD_mz3)
#
#
#index_peak_fz3 = find_peaks(PSD_fz3)[0][0:9]
#peak_fz3 = PSD_fz[index_peak_fz3]
#peak_frequency_fz3 = frequencies_fz3[index_peak_fz3]
#index_peak_mz3 = find_peaks(PSD_mz3)[0][0:9]
#peak_mz3 = PSD_mz3[index_peak_mz3]
#peak_frequency_mz3 = frequencies_mz3[index_peak_mz3]
#peak_fz3 = max(PSD_fz3)
#peak_mz3 = max(PSD_mz3)
#peak_fz = np.sort(PSD_fz)[-2::]
#peak_mz = np.sort(PSD_mz)[-2::]
#peak_frequency_fz3 = frequencies_fz[np.where(PSD_fz3 == peak_fz3)[0][0]]
#peak_frequency_mz3 = frequencies_mz[np.where(PSD_mz3 == peak_mz3)[0][0]]


# =============================================================================
# Testing Genetic Algorithm from OpenMDAO
## =============================================================================
#class ActuatorDisc(om.ExplicitComponent):
#    """Simple wind turbine model based on actuator disc theory"""
#
#    def setup(self):
#
#        # Inputs
#        self.add_input('a', 0.5, desc="Induced Velocity Factor")
#        self.add_input('A', 1, units="m**2", desc="Rotor disc area")
#        self.add_input('rho', 1.225, units="kg/m**3", desc="air density")
#        self.add_input('Vu', 10.0, units="m/s", desc="Freestream air velocity, upstream of rotor")
#
#        # Outputs
#        self.add_output('Vr', 0.0, units="m/s",
#                        desc="Air velocity at rotor exit plane")
#        self.add_output('Vd', 0.0, units="m/s",
#                        desc="Slipstream air velocity, downstream of rotor")
#        self.add_output('Ct', 0.0, desc="Thrust Coefficient")
#        self.add_output('thrust', 0.0, units="N",
#                        desc="Thrust produced by the rotor")
#        self.add_output('Cp', 0.0, desc="Power Coefficient")
#        self.add_output('power', 0.0, units="W", desc="Power produced by the rotor")
#
#        # Every output depends on `a`
#        self.declare_partials(of='*', wrt='a', method='cs')
#
#        # Other dependencies
#        self.declare_partials(of='Vr', wrt=['Vu'], method='cs')
#        self.declare_partials(of=['thrust', 'power'], wrt=['xy', 'rho', 'Vu'], method='cs')
#
#    def compute(self, inputs, outputs):
#        """ Considering the entire rotor as a single disc that extracts
#        velocity uniformly from the incoming flow and converts it to
#        power."""
#
#        a = inputs['a']
#        Vu = inputs['Vu']
#        Area = inputs['A']
#        qA = .5 * inputs['rho'] * Area * Vu ** 2
#
#        outputs['Vd'] = Vd = Vu * (1 - 2 * a)
#        outputs['Vr'] = .5 * (Vu + Vd)
#
#        outputs['Ct'] = Ct = 4 * a * (1 - a)
#        outputs['thrust'] = Ct * qA
#
#        outputs['Cp'] = Cp = Ct * (1 - a)
#        outputs['power'] = Cp * qA * Vu
#
#
#prob = om.Problem()
#model = prob.model
#model.add_subsystem("a_disc", ActuatorDisc(), promotes_inputs=['a', 'xy', 'rho', 'Vu'])
#model.add_design_var('A', lower = 0.1, upper = 10)
#model.add_design_var('a', lower = 0, upper=model.a_disclget_val('A'))
#
#model.add_objective('a_disc.thrust', scaler = 1)
#model.add_objective('a_disc.power', scaler = -1)
#
#prob.driver = om.SimpleGADriver()
#prob.driver.options['bits'] = {"a":8, "xy":32}
#prob.driver.options["pop_size"] = 200
#prob.driver.options["compute_pareto"] = True
#
#prob.setup()
#prob.set_val('a', 0.5)
#prob.set_val('xy', np.array([[2,3],[1,2]]))
#prob.set_val('rho', 1.225, units='kg/m**3')
#prob.set_val('Vu', 10.0, units='m/s')
#prob.run_driver()
#print(prob.get_val('xy'))
#print(prob.get_val('a'))
# =============================================================================
#         Testing calculate function
# =============================================================================
#harmonic_freq = 4*62/(2*np.pi)
#file_name = "/home/HT/ge92sos/Results/03_Optimization/2025-02-21_10_51_43_post/10_51_43_post/post_dat_loads_base.dat"       
#data = open(file_name, 'r')
#    
#data = data.read().splitlines(True)
#t0 = list(map(tryFloat, data[4].strip().split()))[0]
#t1 = list(map(tryFloat, data[5].strip().split()))[0]
#
##start_index = user_defined["remove_data_start_index"]
##end_index = user_defined["remove_data_end_index"]
#
#loads = np.zeros((len(data[10:-10]), 6))
#thrust = np.zeros((len(data[10:-10]),1))
#for index, line in enumerate(data[10:-10]):
#    line_float = list(map(tryFloat, line.strip().split()))
#    loads[index, :] = line_float[1:7]
#    thrust = np.sqrt(loads[index, 1]**2+loads[index, 2]**2)
#
#mean_thrust = np.mean(thrust)
#
#fft_fx = 2*np.abs(fft((loads[:, 0]-np.mean(loads[:, 0]))/len(loads[:,0])))
#fft_fy = 2*np.abs(fft((loads[:, 1]-np.mean(loads[:, 1]))/len(loads[:,0])))
#fft_fz = 2*np.abs(fft((loads[:, 2]-np.mean(loads[:, 2]))/len(loads[:,0])))
#fft_mx = 2*np.abs(fft((loads[:, 3]-np.mean(loads[:, 3]))/len(loads[:,0])))
#fft_my = 2*np.abs(fft((loads[:, 4]-np.mean(loads[:, 4]))/len(loads[:,0])))
#fft_mz = 2*np.abs(fft((loads[:, 5]-np.mean(loads[:, 5]))/len(loads[:,0])))
#
#freq_fft = fftfreq(fft_fx.size, d=t1-t0)
#
#plt.plot(freq_fft, fft_fx)
#index_peak_fx = find_peaks(fft_fx)[0]
#index_peak_fy = find_peaks(fft_fy)[0]
#index_peak_fz = find_peaks(fft_fz)[0]
#index_peak_mx = find_peaks(fft_mx)[0]
#index_peak_my = find_peaks(fft_my)[0]
#index_peak_mz = find_peaks(fft_mz)[0]
#
#
#peak_fx = fft_fx[index_peak_fx]
#peak_fy = fft_fy[index_peak_fy]
#peak_fz = fft_fz[index_peak_fz]
#peak_mx = fft_mx[index_peak_mx]
#peak_my = fft_my[index_peak_my]
#peak_mz = fft_mz[index_peak_mz]
#
#freq_peak_fx = freq_fft[index_peak_fx]
#freq_peak_fy = freq_fft[index_peak_fy]
#freq_peak_fz = freq_fft[index_peak_fz]
#freq_peak_mx = freq_fft[index_peak_mx]
#freq_peak_my = freq_fft[index_peak_my]
#freq_peak_mz = freq_fft[index_peak_mz]
#
#n_harmonic_amplitude_fx = peak_fx[np.argwhere(np.abs(freq_peak_fx-harmonic_freq)==np.min(np.abs(freq_peak_fx-harmonic_freq)))]
#n_harmonic_amplitude_fy = peak_fy[np.argwhere(np.abs(freq_peak_fy-harmonic_freq)==np.min(np.abs(freq_peak_fy-harmonic_freq)))]
#n_harmonic_amplitude_fz = peak_fz[np.argwhere(np.abs(freq_peak_fz-harmonic_freq)==np.min(np.abs(freq_peak_fz-harmonic_freq)))]
#n_harmonic_amplitude_mx = peak_mx[np.argwhere(np.abs(freq_peak_mx-harmonic_freq)==np.min(np.abs(freq_peak_mx-harmonic_freq)))]
#n_harmonic_amplitude_my = peak_my[np.argwhere(np.abs(freq_peak_my-harmonic_freq)==np.min(np.abs(freq_peak_my-harmonic_freq)))]
#n_harmonic_amplitude_mz = peak_mz[np.argwhere(np.abs(freq_peak_mz-harmonic_freq)==np.min(np.abs(freq_peak_mz-harmonic_freq)))]
#
#vibration_index = (np.sqrt(n_harmonic_amplitude_fx**2+
#                           n_harmonic_amplitude_fy**2+
#                           n_harmonic_amplitude_fz**2)
#                + 1/0.5*np.sqrt(
#                        n_harmonic_amplitude_mx**2+
#                        n_harmonic_amplitude_my**2+
#                        n_harmonic_amplitude_mz**2))[0][0]
#print(vibration_index)
#print(mean_thrust)
# =============================================================================
# 
# =============================================================================
import bisect
from datetime import datetime

def insert_sorted(filename, new_entry):
    """
    Inserts a new entry into a sorted text file while maintaining order.
    
    Args:
        filename (str): The name of the text file.
        new_entry (tuple): A tuple (datetime, result) to be inserted.
    """
    try:
        # Read existing data from file
        with open(filename, 'r') as file:
            lines = file.readlines()
            lines = [tuple(line.strip().split(' ', 2)) for line in lines]
            print(lines)
    except FileNotFoundError:
        # If file doesn't exist, start with an empty list
        lines = []
    
    # Extract timestamps for sorting manually
    results = [entry[1] for entry in lines]
    index = bisect.bisect(results, new_entry[1])
    lines.insert(index, new_entry)
    
    # Write back to file
    with open(filename, 'w') as file:
        file.write('\n'.join([f"{dt} {res} {thrust}" for dt, res, thrust in lines]) + '\n')
    
def sort_file_by_results(filename):
    """
    Sorts the text file based on the results column.
    
    Args:
        filename (str): The name of the text file.
    """
    try:
        # Read existing data from file
        with open(filename, 'r') as file:
            lines = file.readlines()
            lines = [tuple(line.strip().split(' ', 2)) for line in lines]
            lines_wo_header = lines[1:]
    except FileNotFoundError:
        print("File not found.")
        return
    
    # Sort based on the result column
    lines_wo_header.sort(key=lambda x: x[1])
    if len(lines_wo_header) > 10:
        lines_wo_header = lines_wo_header[:10]
    lines = [lines[0]]+ lines_wo_header
    print(lines)
    # Write back to file
    with open(filename, 'w') as file:
        file.write('\n'.join([f"{dt} {res} {thrust}" for dt, res, thrust in lines]) + '\n')
        
file_path = "./best_designs.dat"
vibration_index = 4562
mean_thrust = 3600
sort_file_by_results(file_path)
insert_sorted(file_path, (datetime.now().strftime("%Y-%m-%d__%H_%M_%S"), str(vibration_index), str(mean_thrust)))