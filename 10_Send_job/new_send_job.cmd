#!/bin/bash
#SBATCH -J UH_60A_Simulation_v4
#SBATCH -D ./
#SBATCH -o ./%x.%j.out
#SBATCH -e ./%x.%j.err
#SBATCH --get-user-env
#SBATCH --export=NONE
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=10
#SBATCH --partition=HT-GPU
 

source ../Optimization_Env/bin/activate
cd ../02_Aerodynamic_studies/08_Comparison_papers/03_Simulation_UH_60A/
python Simulation_comparison_UH_60A.py
