#!/bin/bash
#SBATCH -J optimization_trial
#SBATCH -D ./
#SBATCH -o ./%x.%j.out
#SBATCH -e ./%x.%j.err
#SBATCH --get-user-env
#SBATCH --export=NONE
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=20
#SBATCH --partition=HT-GPU
 

source Optimization_Env/bin/activate
cd 02_Aerodynamic_studies/06_Timestep/
python convergence_study_timestep.py
