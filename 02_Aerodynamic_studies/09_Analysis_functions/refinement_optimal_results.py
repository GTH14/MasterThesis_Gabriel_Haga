import os
def refine_optimal_res(log_filename):
    mesh_params = dict()
    log_file = open(log_filename, 'r')
    log_file = log_file.read().splitlines(True)
    if len(log_file) == 16:
        mesh_params[""]
    pass

if __name__ == "__main__":
    folder_generation = "Z:/TUM-PC/generation_0/2025-05-09__14_44_49_input"
    log_filename = os.path.join(folder_generation, "log_file.txt")
    refine_optimal_res(log_filename)