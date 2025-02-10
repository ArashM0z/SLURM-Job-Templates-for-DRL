.PHONY: install dev lint test validate clean
install: ; pip install -e .
dev: ; pip install -e ".[dev]"
lint: ; ruff check src tests
test: ; pytest --cov=slurm_templates --cov-report=term-missing
validate: ; for f in templates/*.sbatch; do slurm-validate $$f; done
clean: ; rm -rf build dist *.egg-info .pytest_cache .ruff_cache
