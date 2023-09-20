#!/bin/bash
#SBATCH --job-name=hp-sweep
#SBATCH --array=0-63%8
#SBATCH --gpus=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=12:00:00
#SBATCH --output=logs/sweep-%A_%a.out

set -euo pipefail

CONFIGS=(configs/sweep/*.yaml)
CONFIG=${CONFIGS[$SLURM_ARRAY_TASK_ID]}

module load python/3.11 cuda/12.2
source ~/venvs/drl/bin/activate

python train.py --config "$CONFIG" --tag "sweep-$SLURM_ARRAY_JOB_ID-$SLURM_ARRAY_TASK_ID"
