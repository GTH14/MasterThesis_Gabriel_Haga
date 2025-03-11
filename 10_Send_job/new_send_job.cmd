#!/bin/bash
#SBATCH -J caradonna_tung_simulation_corr
#SBATCH -D ./
#SBATCH -o ./%x.%j.out
#SBATCH -e ./%x.%j.err
#SBATCH --get-user-env
#SBATCH --export=NONE
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=10
#SBATCH --partition=HT-GPU
 

source ../Optimization_Env/bin/activate
cd ../02_Aerodynamic_studies/08_Comparison_papers/02_Simulation/
python Simulation_comparison.py
