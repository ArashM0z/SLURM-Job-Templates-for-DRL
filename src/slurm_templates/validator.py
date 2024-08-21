"""Parse and validate SLURM sbatch scripts."""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path


_DIRECTIVE_RE = re.compile(r"^#SBATCH\s+(--?[A-Za-z0-9-]+)(?:[\s=](.+))?\s*$")
_REQUIRED_DIRECTIVES = ("--time", "--output")
_RESOURCE_DIRECTIVES = ("--nodes", "--ntasks", "--cpus-per-task", "--gpus",
                       "--gres", "--mem")


@dataclass(frozen=True)
class SBatchDirective:
    key: str
    value: str | None


@dataclass
class SBatchScript:
    shebang: str
    directives: list[SBatchDirective] = field(default_factory=list)
    body: list[str] = field(default_factory=list)

    def get(self, key: str) -> str | None:
        for d in self.directives:
            if d.key == key:
                return d.value
        return None

    def has(self, key: str) -> bool:
        return any(d.key == key for d in self.directives)


def parse_sbatch(text: str) -> SBatchScript:
    lines = text.splitlines()
    if not lines or not lines[0].startswith("#!"):
        raise ValueError("missing shebang on first line")
    script = SBatchScript(shebang=lines[0])
    in_header = True
    for raw in lines[1:]:
        if in_header and raw.startswith("#SBATCH"):
            m = _DIRECTIVE_RE.match(raw)
            if not m:
                raise ValueError(f"unparseable directive: {raw!r}")
            script.directives.append(SBatchDirective(m.group(1), m.group(2)))
        elif in_header and raw.strip() == "":
            script.body.append(raw)
        else:
            in_header = False
            script.body.append(raw)
    return script


@dataclass
class ValidationReport:
    ok: bool
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def validate_sbatch(script: SBatchScript) -> ValidationReport:
    errors: list[str] = []
    warnings: list[str] = []

    for req in _REQUIRED_DIRECTIVES:
        if not script.has(req):
            errors.append(f"missing required directive: {req}")

    if not any(script.has(k) for k in _RESOURCE_DIRECTIVES):
        warnings.append("no resource directive (--nodes / --ntasks / --gres) set; "
                        "the job will default to scheduler limits")

    # set -euo pipefail is a strong best-practice in sbatch bodies
    if not any("set -euo pipefail" in line for line in script.body):
        warnings.append("body does not set `-euo pipefail`; failed commands "
                        "will not stop the job")

    return ValidationReport(ok=not errors, errors=errors, warnings=warnings)


def cli_main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("script", type=Path)
    args = p.parse_args(argv)
    text = args.script.read_text()
    script = parse_sbatch(text)
    report = validate_sbatch(script)
    for e in report.errors:
        print(f"error: {e}", file=sys.stderr)
    for w in report.warnings:
        print(f"warning: {w}", file=sys.stderr)
    print(f"{args.script}: {'ok' if report.ok else 'INVALID'} "
          f"({len(report.errors)} errors, {len(report.warnings)} warnings)")
    return 0 if report.ok else 1
