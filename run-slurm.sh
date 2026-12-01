#!/usr/bin/env bash
#SBATCH --job-name=propeller-deap
#SBATCH --ntasks=1
#SBATCH --output=%x-%j.out

set -euo pipefail
root=${DEPLOYMENT_DIR:-${SLURM_SUBMIT_DIR:?Execute sbatch a partir da raiz do deployment}}
export RESULTS_DIR=${RESULTS_DIR:-"$root/results"}
export MPLBACKEND=Agg
cd "$root/examples/deap"
exec "$root/.venv/bin/python" Script_optimization_DEAP.py
