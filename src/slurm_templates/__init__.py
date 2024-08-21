"""SLURM sbatch templates + a tiny validator."""

from slurm_templates.validator import (
    SBatchDirective,
    SBatchScript,
    parse_sbatch,
    validate_sbatch,
)

__all__ = ["SBatchDirective", "SBatchScript", "parse_sbatch", "validate_sbatch"]
__version__ = "0.3.0"
