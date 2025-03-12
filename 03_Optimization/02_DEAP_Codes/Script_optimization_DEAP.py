import random

from deap import base
from deap import creator
from deap import tools

creator.create("FitnessMulti", base.Fitness, weights=(-1.0, 0.2))
creator.create("Individual", list, fitness=creator.FitnessMax)