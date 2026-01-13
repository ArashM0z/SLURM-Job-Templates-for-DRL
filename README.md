# SLURM Job Templates

Production-grade sbatch templates for PyTorch training on shared HPC
clusters, plus a small Python validator (`slurm-validate`) that parses
each script and flags missing directives, missing `set -euo pipefail`,
or absent resource requests.

## Templates

| File | Purpose |
| --- | --- |
| [`templates/single_gpu.sbatch`](templates/single_gpu.sbatch) | one node, one GPU |
| [`templates/ddp_multi_node.sbatch`](templates/ddp_multi_node.sbatch) | multi-node `torchrun` DDP with `c10d` rendezvous + NCCL IB |
| [`templates/array_sweep.sbatch`](templates/array_sweep.sbatch) | hyperparameter sweep as a SLURM array |
| [`templates/container.sbatch`](templates/container.sbatch) | Apptainer / Singularity container run |

Defaults target Compute Canada / DRAC clusters (Cedar / Graham / Beluga),
but the partition / module-load lines are commented for easy retargeting.

## Validator

```bash
pip install -e ".[dev]"
slurm-validate templates/ddp_multi_node.sbatch
# templates/ddp_multi_node.sbatch: ok (0 errors, 0 warnings)
```

Validator rules:

- **error** — missing `--time` or `--output`.
- **warning** — no resource directive (`--nodes` / `--ntasks` /
  `--gres` / `--mem`).
- **warning** — body does not enable `set -euo pipefail`.

## Layout

```
templates/                   # 4 production-grade sbatch templates
src/slurm_templates/         # parse_sbatch + validate_sbatch + CLI
tests/                       # round-trip parse + every template validates
```
