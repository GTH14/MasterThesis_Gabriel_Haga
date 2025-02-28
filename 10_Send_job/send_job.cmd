#!/bin/bash
#SBATCH -J optimization_limited_max_gen
#SBATCH -D ./
#SBATCH -o ./%x.%j.out
#SBATCH -e ./%x.%j.err
#SBATCH --get-user-env
#SBATCH --export=NONE
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=20
#SBATCH --partition=HT-GPU
 

source ../Optimization_Env/bin/activate
cd ../03_Optimization/00_Codes
python optimization_script_differential_algorithm.py
