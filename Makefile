PYTHON = python3


install :
	python3 -m venv venv
	venv/bin/pip install --upgrade pip
	venv/bin/pip install -r requirements.txt
	@echo "Installation complete!  Activate with: source venv/bin/activate"

run:
	@$(PYTHON) a_maze_ing.py config.txt || true

debug :
	$(PYTHON) -m pdb a_maze_ing.py config.txt

clean :
	@echo "Cleaning up..."
	@find . -name "__pycache__" -type d -exec rm -rf {} \; || true
	@find . -name ".mypy_cache" -type d -exec rm -rf {} \; || true
	@rm -rf maze.txt || true

lint :
	@flake8 . || true
	@mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs || true

.PHONY: all active close install run debug clean lint