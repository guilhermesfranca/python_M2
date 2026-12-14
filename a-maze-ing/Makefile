PYTHON       ?= python3
VENV         ?= .venv
VENV_PYTHON  = $(VENV)/bin/python
PIP          = $(VENV_PYTHON) -m pip
CONFIG       ?= config.txt
MAIN         = a_maze_ing.py
MLX_ARCHIVE  = mlx-2.2.tgz
MLX_WHEEL    = ubuntu/mlx-2.2-py3-none-any.whl

.PHONY: all venv install run debug package clean fclean re lint lint-strict

all: install

venv:
	@if [ ! -x "$(VENV_PYTHON)" ]; then \
		echo "Creating virtual environment in $(VENV)..."; \
		$(PYTHON) -m venv "$(VENV)"; \
	else \
		echo "Using existing virtual environment: $(VENV)"; \
	fi

install: venv
	$(PIP) install ".[dev]"
	@mlx_tmp=$$(mktemp -d); \
	trap 'rm -rf "$$mlx_tmp"' 0; \
	tar -xzf "$(MLX_ARCHIVE)" -C "$$mlx_tmp" && \
	$(PIP) install "$$mlx_tmp/$(MLX_WHEEL)"
	rm -rf build *.egg-info

run:
	$(VENV_PYTHON) $(MAIN) $(CONFIG)

debug:
	$(VENV_PYTHON) -m pdb $(MAIN) $(CONFIG)

package:
	$(PIP) wheel --no-deps --wheel-dir . .

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name "build" -exec rm -rf {} + 
	find . -type d -name "*.egg-info" -exec rm -rf {} + 
	find . -type f -name "*.pyc" -delete

fclean: clean
	rm -rf "$(VENV)"

re: fclean install

lint:
	$(VENV_PYTHON) -m flake8 .
	$(VENV_PYTHON) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(VENV_PYTHON) -m flake8 .
	$(VENV_PYTHON) -m mypy . --strict
