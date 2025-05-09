#!/bin/bash
#SBATCH -J DEAP_bspline_implementation
#SBATCH -D ./
#SBATCH -o ./%x.%j.out
#SBATCH -e ./%x.%j.err
#SBATCH --get-user-env
#SBATCH --export=NONE
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=20
#SBATCH --partition=HT-GPU
 

source ../Optimization_Env/bin/activate
cd ../03_Optimization/02_DEAP_Codes
python Script_optimization_DEAP.py
