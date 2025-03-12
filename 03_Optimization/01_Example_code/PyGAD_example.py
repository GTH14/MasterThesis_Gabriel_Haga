import pygad
import numpy as np


x = np.array([4, -2,3.5, 5, -11, -4.7])
desired_output = 44
f = lambda w1,w2,w3,w4,w5,w6 :  x[1]*w1 + x[3]*w3 + x[3]*w3 + x[4]*w4 + x[5]*w5 + x[6]*w6
def fitness_func(ga_instance, solution, solution_idx):
    output = np.sum(solution*x)
    fitness = 1.0 / np.abs(output - desired_output)
    return fitness

fitness_function = fitness_func

num_generations = 1000
num_parents_mating = 10

sol_per_pop = 50
num_genes = len(x)

init_range_low = -2
init_range_high = 5

parent_selection_type = "sss"
keep_parents = 1

crossover_type = "single_point"

mutation_type = "random"
mutation_percent_genes = 10

ga_instance = pygad.GA(num_generations=num_generations,
                       num_parents_mating=num_parents_mating,
                       fitness_func=fitness_function,
                       sol_per_pop=sol_per_pop,
                       num_genes=num_genes,
                       init_range_low=init_range_low,
                       init_range_high=init_range_high,
                       parent_selection_type=parent_selection_type,
                       keep_parents=keep_parents,
                       crossover_type=crossover_type,
                       mutation_type=mutation_type,
                       mutation_percent_genes=mutation_percent_genes)
ga_instance.run()
solution, solution_fitness, solution_idx = ga_instance.best_solution()
print("Parameters of the best solution : {solution}".format(solution=solution))
print("Fitness value of the best solution = {solution_fitness}".format(solution_fitness=solution_fitness))

prediction = np.sum(np.array(x)*solution)
print("Predicted output based on the best solution : {prediction}".format(prediction=prediction))