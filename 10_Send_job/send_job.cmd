#!/bin/bash
#SBATCH -J optimization_twist_chord_DE
#SBATCH -D ./
#SBATCH -o ./%x.%j.out
#SBATCH -e ./%x.%j.err
#SBATCH --get-user-env
#SBATCH --export=NONE
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=10
#SBATCH --partition=HT-GPU
 

source ../Optimization_Env/bin/activate
cd ../03_Optimization/00_Codes
python optimization_script.py
