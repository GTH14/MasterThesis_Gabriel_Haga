import os
import time
from math import floor
import numpy as np
import matplotlib.pyplot as plt
import signal
import argparse

# Define argument parser
parser = argparse.ArgumentParser(description='Monitor and plot data from a file.')
parser.add_argument('file_path', type=str, help='Path to the file to monitor')
args = parser.parse_args()
FILE_PATH = args.file_path

# Define the file to monitor
#starting_time = "2025-03-21__17_29_38"
#FILE_PATH = os.path.join("/scratch/ge92sos/Results/03_Optimization",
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
    line, = ax.plot([], [], 'b-')
    ax.set_title('Real-Time Vibration Index Thrust')
    ax.set_xlabel('Iteration')
    ax.set_ylabel('Vibration Index')

    plt.ion()  # Turn on interactive mode
    fig2, ax2 = plt.subplots()
    line2, = ax2.plot([], [], 'b-')
    ax2.set_title('Real-Time Vibration Index Thrust')
    ax2.set_xlabel('Iteration')
    ax2.set_ylabel('Vibration Index')

    plt.ion()  # Turn on interactive mode
    fig1, ax1 = plt.subplots()
#    line1, = ax1.scatter([], [], 'b')
    ax1.set_title('Generation Mean Vibration Index Thrust')
    ax1.set_xlabel('Generation')
    ax1.set_ylabel('Average Vibration Index')

    previous_length = 0
    stats = []
    print("Press Ctrl+c to stop the monitoring.")

    signal.signal(signal.SIGINT, signal_handler)
    while run:
        current_content = read_file()
        current_length = len(current_content)
        
        if current_length != previous_length:
            print(f"\nUpdate detected! Current iterations: {current_length}")
            iter_num = np.arange((current_length-249), current_length + 1, 1)
            iter_num2 = np.arange(1, current_length + 1, 1)
            line.set_data(iter_num, current_content[(current_length-250):, 0])
            ax.relim()
            ax.autoscale_view()

            line2.set_data(iter_num2, current_content[:, 0]/current_content[:, 1])      
            ax2.relim()
            ax2.autoscale_view()
            
            index_min = np.unravel_index(np.argmin((current_content[:, 0]/current_content[:, 1]),  axis=None), (current_content[:, 0]/current_content[:, 1]).shape)
            print(min(current_content[:, 0]/current_content[:, 1]))
            print(index_min)
            previous_length = current_length
            
            if current_length%pop_size == 0 or len(stats) == 0:
                stats = gather_by_generation(current_content, previous_stats = stats)
                gen_num = np.arange(1, floor(len(current_content)/pop_size)+1, 1)
                ax1.errorbar(gen_num, stats[:,0], yerr= stats[:,1], fmt='o', ecolor='r', capsize=5)
                
                plt.draw()
                plt.pause(1)
        else:
            print("\nNo changes detected.")
            time.sleep(5)

if __name__ == "__main__":
    main()
