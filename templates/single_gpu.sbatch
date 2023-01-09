#!/bin/bash
#SBATCH --job-name=single-gpu
#SBATCH --gpus=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=08:00:00
#SBATCH --output=logs/%x-%j.out

set -euo pipefail
module load python/3.11 cuda/12.2
source ~/venvs/drl/bin/activate
python "$@"
