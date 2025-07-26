import os
import time
from math import floor
import numpy as np
import matplotlib.pyplot as plt
import signal
import argparse
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 12
})
# Define argument parser
# parser = argparse.ArgumentParser(description='Monitor and plot data from a file.')
# parser.add_argument('file_path', type=str, help='Path to the file to monitor')
# args = parser.parse_args()
# FILE_PATH = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/00_Optimal_no_anhedral/results.dat"
FILE_PATH = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/02_Optimal_anhedral_lim/results_anh_lim.dat"
fig_path = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/02_Optimal_anhedral_lim/Pareto_front_no_anhedral_GA_zoom.pdf"
# Define the file to monitor
#starting_time = "2025-03-21__17_29_38"
#FILE_PATH = os.path.join("/scratch/ge92sos/Results/03_Optimization",
#                         starting_time+"_optimization_results","vibration_index_thrust.dat")
pop_size = 330

run = True
def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return
def gather_by_generation(results, **kwargs):
    previous_data = kwargs.get("previous_stats", None)
#    flag = kwargs.get("flag", None)
    for gen_num in range(len(previous_data), floor(len(results)/pop_size)):
        start_index = gen_num*pop_size
        end_index = (gen_num+1)*pop_size
        mean = np.mean(results[start_index:end_index, 0])
        std = np.std(results[start_index:end_index, 0])
        previous_data.append([mean, std])
    return np.array(previous_data)
def read_file():
    """Read the content of the file."""
    with open(FILE_PATH, 'r') as file:
        data = file.read().splitlines(True)
        results = []
        for line in data[1:]:
            results.append(list(map(tryFloat, line.strip().split()))[1:])
            
        ## print(data[5086+1])
        return np.array(results), data
def signal_handler(sig, frame):
    global run
    print("\nStop signal received. Exiting the program.")
#    exit(0)
    run = False

def main():
    print(f"Monitoring file: {FILE_PATH}")
    if not os.path.exists(FILE_PATH):
        print(f"File '{FILE_PATH}' does not exist. Creating it.")
        os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)
        open(FILE_PATH, 'w').close()

    fig, ax = plt.subplots()
    line, = ax.plot([], [], 'b-')
    ax.set_title('All time Vibration Index')
    ax.set_xlabel('Iteration')
    ax.set_ylabel('Vibration Index')

    fig2, ax2 = plt.subplots()
    line2, = ax2.plot([], [], 'b-')
    ax2.set_title('Thrust')
    ax2.set_xlabel('Iteration')
    ax2.set_ylabel('Thrust Coefficient')

    fig1, ax1 = plt.subplots()
#    line1, = ax1.scatter([], [], 'b')
    ax1.set_title('Generation Mean Vibration Index')
    ax1.set_xlabel('Generation')
    ax1.set_ylabel('Average Vibration Index')
    
    
    fig3, ax3 = plt.subplots(figsize=(8,6))
#    line1, = ax1.scatter([], [], 'b')
    ax3.set_title(r'Vibration index vs thrust coefficient plot for analysis')
    ax3.set_xlabel(r'Thrust coefficient [-]')
    ax3.set_ylabel(r'Vibration Index [-]')
    ax3.set_ylim((1, 3))
    ax3.set_xlim((0.015, 0.045))
    ax3.invert_yaxis()
    ax3.grid(True)
    stats = []

    current_content, raw_data = read_file()
    current_length = len(current_content)
    print(current_content)
    # Discover the minimum and vibration index info and print it out
    index_min_vibration = np.argwhere(abs(current_content[:, 0]) == min(abs(current_content[:, 0])))[0][0]
    index_max_vibration = np.argwhere(abs(current_content[:, 0]) == max(abs(current_content[:, 0])))[0][0]
    
    print("Minimum vibration index info: "+raw_data[index_min_vibration+1])
    print("Maximum vibration index info: "+raw_data[index_max_vibration+1])
    
    # Used if you want use a other optimal solution
    index_vibration_chosen = 1.442 # Put the desire index vibration
    index_chosen = np.argwhere(abs(current_content[:, 0]-index_vibration_chosen) == min(abs(current_content[:, 0]-index_vibration_chosen)))[0][0]
    print("Chosen point info: " + raw_data[index_chosen+1])
    
    index_thrust_chosen = 0.0397 # Put the desire index vibration
    index_chosen_thrust = np.argwhere(abs(current_content[:, 2]-index_thrust_chosen) == min(abs(current_content[:, 2]-index_thrust_chosen)))[0][0]
    print("Chosen point by thrust info: " + raw_data[index_chosen_thrust+1])
#    iter_num = np.arange((current_length-249), current_length + 1, 1)
    iter_num = np.arange(1, current_length + 1, 1)
    
    line.set_data(iter_num, current_content[:, 0])
    ax.relim()
    ax.autoscale_view()

    line2.set_data(iter_num, current_content[:, 2])      
    ax2.relim()
    ax2.autoscale_view()    
    
    stats = gather_by_generation(current_content, previous_stats = stats)
    gen_num = np.arange(1, floor(len(current_content)/pop_size)+1, 1)
    if len(gen_num) != 0:
        ax1.errorbar(gen_num, stats[:,0], yerr= stats[:,1], fmt='o', ecolor='r', capsize=5)
    
    ax3.scatter(current_content[:, 2], current_content[:, 0])
    ax3.scatter(current_content[(index_min_vibration,index_chosen_thrust), 2], current_content[(index_min_vibration,index_chosen_thrust), 0], color='r', marker="+",label = r'Interesting points')
    ax3.annotate(rf"Individual 1: [{current_content[index_min_vibration, 2]:.3f}, {current_content[index_min_vibration, 0]:.3f}]",
                 (current_content[index_min_vibration, 2], current_content[index_min_vibration, 0]),
                 textcoords="offset points", xytext=(3, 8),
                 fontsize=10, ha="left", va="bottom")
    ax3.annotate(rf"Individual 2: [{current_content[index_chosen_thrust, 2]:.3f}, {current_content[index_chosen_thrust, 0]:.3f}]",
                 (current_content[index_chosen_thrust, 2], current_content[index_chosen_thrust, 0]),
                 textcoords="offset points", xytext=(-60, 5),
                 fontsize=10, ha="left", va="bottom")
    ax3.legend(loc='lower left')
    # ax3.scatter(current_content[index_chosen_thrust, 2], current_content[index_chosen_thrust, 0], color='r')
    fig3.savefig(fig_path, backend="pgf")
    plt.show()


if __name__ == "__main__":
    main()
