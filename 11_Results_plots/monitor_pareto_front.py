import os
import time
from math import floor, ceil
import numpy as np
import matplotlib.pyplot as plt
import signal
import argparse

# Define argument parser
parser = argparse.ArgumentParser(description='Monitor and plot data from a file.')
parser.add_argument('file_path', type=str, help='Path to the file to monitor')
args = parser.parse_args()
FILE_PATH = args.file_path
#starting_time = "2025-03-21__17_56_42"
#FILE_PATH = os.path.join("/scratch/ge92sos/Results/03_Optimization/Trial_ch3tw2sw2airfoil3/",
#                         starting_time+"_optimization_results","vibration_index_thrust.dat")
pop_size = 250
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

def pareto_front_calculate(results, passed, pareto_fronts):
    if not(passed):
        for gen_num in range(ceil(len(results)/pop_size)):
            start_index = gen_num*pop_size
            end_index = (gen_num+1)*pop_size
            pareto_front = np.sort(results[start_index:end_index], axis = 0)
            pareto_fronts.append(pareto_front)
            passed = True
    else:
        gen_num = ceil(len(results)/pop_size)
        start_index = gen_num*pop_size
        end_index = len(results)
        pareto_front = np.sort(results[start_index:end_index], axis = 0)
        pareto_fronts.pop()
        pareto_fronts.append(pareto_front)
        
    return pareto_fronts
        
def read_file():
    """Read the content of the file."""
    with open(FILE_PATH, 'r') as file:
        data = file.read().splitlines(True)
        results = []
        for line in data[1:]:
            results.append(list(map(tryFloat, line.strip().split()))[1:])
        return np.array(results)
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

    plt.ion()  # Turn on interactive mode
    fig, ax = plt.subplots()
#    line, = ax.plot([], [], 'b-')
    fig.gca().invert_yaxis()
    ax.set_title('Real-Time Pareto Front')
    ax.set_xlabel('Thrust')
    ax.set_ylabel('-Vibration Index')
    
    previous_length = 0
    print("Press Ctrl+c to stop the monitoring.")

    signal.signal(signal.SIGINT, signal_handler)
    
    pareto_fronts = []
    passed = False
    while run:
        current_content = read_file()
        current_length = len(current_content)
#        if keyboard.is_pressed('esc'):
#            print("\nStop button pressed. Exiting the program.")
#            break

        if current_length != previous_length:
            print(f"\nUpdate detected! Current iterations: {current_length}")
            pareto_fronts = pareto_front_calculate(current_content, passed, pareto_fronts)
            for gen_num in range(ceil(len(current_content)/pop_size)):
                ax.plot(pareto_fronts[gen_num][:,1], pareto_fronts[gen_num][:,0],'o-', label = f"Generation {gen_num}")
            ax.relim()
            ax.autoscale_view()
            ax.legend()
            plt.draw()
            plt.pause(1)
            previous_length = current_length
            
        else:
            print("\nNo changes detected.")
            time.sleep(5)

if __name__ == "__main__":
    main()
