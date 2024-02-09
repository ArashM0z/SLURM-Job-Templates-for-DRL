#!/bin/bash
#SBATCH --job-name=apptainer-job
#SBATCH --gpus=1
#SBATCH --time=12:00:00
#SBATCH --output=logs/%x-%j.out

set -euo pipefail
module load apptainer
apptainer run --nv \
    --bind /scratch/$USER:/scratch \
    --bind $PWD:/workspace \
    containers/drl.sif \
    python /workspace/train.py "$@"
