PYTHON = python3
PACMAN = uv sync
DEBUG_ARGS = -m pdb

MAIN = a_maze_ing.py
CONFIG = config.txt

MYPY_ARGS = --warn-return-any --warn-unused-ignores --ignore-missing-imports \
			--disallow-untyped-defs --check-untyped-defs

install:
	@$(PACMAN)

run:
	@$(PYTHON) $(MAIN) $(CONFIG)

debug:
	@$(PYTHON) $(DEBUG_ARGS) $(MAIN)

clean:
	@find . -type d \( -name ".mypy_cache" -o -name "__pycache__" \) -prune -exec rm -rf {} +

lint:
	@flake8 .
	@mypy . $(MYPY_ARGS)

lint-strict:
	@flake8 .
	@mypy . --strict

.PHONY: install run debug clean lint lint-strict
