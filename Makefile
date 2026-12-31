PYTHON = python3
MAIN = a_maze_ing.py
CONFIG = config.txt
MYPY_ARGS = --warn-return-any --warn-unused-ignores --ignore-missing-imports \
			--disallow-untyped-defs --check-untyped-defs

install: ;

run:
	@$(PYTHON) $(MAIN) $(CONFIG)

debug: ;

clean:
	@find . -type d \( -name ".mypy_cache" -o -name "__pycache__" \) -prune -exec rm -rf {} +

lint:
	@flake8 .
	@mypy . $(MYPY_ARGS)

lint-strict:
	@flake8 .
	@mypy . --strict

.PHONY: install run debug clean lint lint-strict
