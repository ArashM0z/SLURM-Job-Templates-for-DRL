# SLURM job templates

Production-quality SLURM job templates I've used for distributed PyTorch training on shared university HPC clusters.

Includes:

- Single-node single-GPU template (`single_gpu.sbatch`)
- Multi-node DistributedDataParallel template (`ddp_multi_node.sbatch`)
- Hyperparameter sweep array template (`array_sweep.sbatch`)
- Apptainer / Singularity container template (`container.sbatch`)
- Common partition / time / memory presets for ARC (UCalgary), DRAC (Compute Canada), and Cedar/Graham/Beluga.

## Quickstart

```bash
sbatch ddp_multi_node.sbatch \
    --export=ALL,EPOCHS=100,LR=1e-4,MODEL=sed2am \
    --nodes=4 --gpus-per-node=4 \
    --time=24:00:00 --partition=gpu-v100
```
