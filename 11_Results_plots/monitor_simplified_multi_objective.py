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
    "font.size": 14
})

# # Define argument parser
# parser = argparse.ArgumentParser(description='Monitor and plot data from a file.')
# parser.add_argument('file_path', type=str, help='Path to the file to monitor')
# parser.add_argument('pop_size', type=int, help='Population size')
# parser.add_argument('num_points_to_see', type=int, help='Number of points to select')
# args = parser.parse_args()
# FILE_PATH = args.file_path
# POP_SIZE = args.pop_size
# NUM_POINTS = args.num_points_to_see

FILE_PATH = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/results_mulit.dat"
POP_SIZE = 330
NUM_POINTS = 5
fig_path = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/Pareto_front_Multi_marked.pdf"
# Define the file to monitor
#starting_time = "2025-03-21__17_29_38"
#FILE_PATH = os.path.join("/scratch/ge92sos/Results/03_Optimization",
#                         starting_time+"_optimization_results","vibration_index_thrust.dat")
# pop_size = 330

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
    for gen_num in range(len(previous_data), floor(len(results)/POP_SIZE)):
        start_index = gen_num*POP_SIZE
        end_index = (gen_num+1)*POP_SIZE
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

def is_dominated(point, other_point):
    """Check if `point` is dominated by `other_point` in all objectives (minimization)."""
    return all(o <= p for p, o in zip(point, other_point)) and any(o < p for p, o in zip(point, other_point))

def identify_pareto_front(points):
    """
    Identify the Pareto front from a list of points.
    Each point is a list of objective values.
    """
    pareto_front = []
    for i, point in enumerate(points):
        dominated = False
        for j, other_point in enumerate(points):
            if i != j and is_dominated(point, other_point):
                dominated = True
                break
        if not dominated:
            pareto_front.append(point)
    return pareto_front

def is_dominated_mixed(point, other_point, objectives):
    """
    Mixed min/max objectives.
    `objectives` is a list like ['max', 'min'] for each objective.
    """
    assert len(point) == len(other_point) == len(objectives)
    
    better_or_equal = []
    strictly_better = []
    
    for p, o, obj in zip(point, other_point, objectives):
        if obj == 'min':
            better_or_equal.append(o <= p)
            strictly_better.append(o < p)
        elif obj == 'max':
            better_or_equal.append(o >= p)
            strictly_better.append(o > p)
        else:
            raise ValueError("Objective must be 'min' or 'max'")
    
    return all(better_or_equal) and any(strictly_better)

def identify_pareto_front_mixed(points, objectives):
    pareto_front = []
    for i, point in enumerate(points):
        dominated = False
        for j, other_point in enumerate(points):
            if i != j and is_dominated_mixed(point, other_point, objectives):
                dominated = True
                break
        if not dominated:
            pareto_front.append(point)
    
    return pareto_front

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
    ax3.set_title(r'Pareto front for analysis')
    ax3.set_xlabel(r'Thrust coefficient $[-]$')
    ax3.set_ylabel(r'Vibration Index $[-]$')
    # ax3.set_ylim((1, 3))
    # ax3.set_xlim((0.015, 0.045))
    ax3.grid(True)
    ax3.invert_yaxis()
    stats = []

    current_content, raw_data = read_file()
    objective_points = current_content[:,[0,2]]
    
    current_length = len(current_content)
    pareto_front_line = np.array(identify_pareto_front_mixed(objective_points, objectives=['min', 'max']))

    
    iter_num = np.arange(1, current_length + 1, 1)
    
    line.set_data(iter_num, current_content[:, 0])
    ax.relim()
    ax.autoscale_view()

    line2.set_data(iter_num, current_content[:, 2])      
    ax2.relim()
    ax2.autoscale_view()    
    
    stats = gather_by_generation(current_content, previous_stats = stats)
    gen_num = np.arange(1, floor(len(current_content)/POP_SIZE)+1, 1)
    if len(gen_num) != 0:
        ax1.errorbar(gen_num, stats[:,0], yerr= stats[:,1], fmt='o', ecolor='r', capsize=5)
    
    ax3.scatter(current_content[:, 2], current_content[:, 0])
    ax3.scatter(pareto_front_line[:,1], pareto_front_line[:,0])
    
    # Used if you want use a other optimal solution
    index_vibration_chosen = 0.387 # Put the desire index vibration
    index_chosen = np.argwhere(abs(current_content[:, 0]-index_vibration_chosen) == min(abs(current_content[:, 0]-index_vibration_chosen)))[0][0]
    print("Chosen point info: " + raw_data[index_chosen+1])
    
    points_spread = np.linspace(np.min(pareto_front_line[:,0]), np.max(pareto_front_line[:,0]), NUM_POINTS)
    print("Selected points: Datetime Vibration_index Power_coeff Thrust_coeff \n")
    for index, point_selected in enumerate(points_spread[1:-1]):
        index_select_pareto = np.argwhere(np.abs(pareto_front_line[:,0]-point_selected) == np.min(np.abs(pareto_front_line[:,0]-point_selected)))[0][0]
        points_select = pareto_front_line[index_select_pareto,0]
        index_info = np.argwhere(np.abs(objective_points[:, 0]-points_select) == np.min(np.abs(objective_points[:, 0]-points_select)))[0][0]
        x = ax3.scatter(current_content[index_info, 2], current_content[index_info, 0], color='g', marker="x",label = r'Interesting points')
        ax3.annotate(f"Individual {index+1}",
                 (current_content[index_info, 2], current_content[index_info, 0]),
                 textcoords="offset points", xytext=(1, 1),
                 fontsize=12, ha="left", va="bottom")
        print(raw_data[index_info+1])
    ax3.legend(handles=[x])
    fig3.savefig(fig_path)
    plt.show()

if __name__ == "__main__":
    main()
