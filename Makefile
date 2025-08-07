# PHONY does not check if the file exists or not, it will always run the command
.PHONY: lint
.PHONY: lint-pylint
.PHONY: lint-black
.PHONY: lint-mypy
.PHONY: install-reps
.PHONY: save-deps


lint: lint-pylint lint-black lint-mypy

lint-pylint:
	pylint --rcfile=.pylintrc ./Full || true

lint-black:
	black *.py

lint-mypy:
	mypy .

install-reps:
	python3 -m pip install -r requirements.txt

save-deps:
	python3 -m pip freeze > requirements.txt