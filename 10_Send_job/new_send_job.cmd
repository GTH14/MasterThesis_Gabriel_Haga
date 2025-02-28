#!/bin/bash
export OMP_NUM_THREADS=10
 

source ../Optimization_Env/bin/activate
cd ../03_Optimization/00_Codes
python optimization_script_differential_algorithm.py
