from pathlib import Path

import pytest

from slurm_templates.validator import (
    parse_sbatch,
    validate_sbatch,
)


_TEMPLATES = Path(__file__).resolve().parents[1] / "templates"


@pytest.mark.parametrize("name", [
    "single_gpu.sbatch", "ddp_multi_node.sbatch",
    "array_sweep.sbatch", "container.sbatch",
])
def test_packaged_templates_parse_and_validate(name: str):
    path = _TEMPLATES / name
    if not path.exists():
        pytest.skip(f"template not present: {name}")
    text = path.read_text()
    script = parse_sbatch(text)
    report = validate_sbatch(script)
    assert report.ok, report.errors


def test_parser_requires_shebang():
    with pytest.raises(ValueError):
        parse_sbatch("#SBATCH --time=01:00:00\n")


def test_parser_extracts_directive_value():
    text = "#!/bin/bash\n#SBATCH --time=04:00:00\n#SBATCH --gres=gpu:2\n\necho hello\n"
    script = parse_sbatch(text)
    assert script.get("--time") == "04:00:00"
    assert script.get("--gres") == "gpu:2"


def test_validator_flags_missing_required():
    text = "#!/bin/bash\necho hi\n"
    script = parse_sbatch(text)
    report = validate_sbatch(script)
    assert not report.ok
    assert any("--time" in e for e in report.errors)


def test_validator_warns_when_pipefail_missing():
    text = "#!/bin/bash\n#SBATCH --time=01:00:00\n#SBATCH --output=log\n\necho hi\n"
    script = parse_sbatch(text)
    report = validate_sbatch(script)
    assert report.ok
    assert any("pipefail" in w for w in report.warnings)
