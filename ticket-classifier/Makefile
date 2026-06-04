.PHONY: install dev test lint format clean docker-build docker-run

# Installation
install:
	pip install -r requirements.txt

dev:
	pip install -r requirements.txt
	pip install -e .
	pre-commit install

# Testing
test:
	pytest tests/ -v --cov=src

test-api:
	pytest tests/test_api.py -v

# Code quality
lint:
	flake8 src/ tests/
	black --check src/ tests/

format:
	black src/ tests/
	isort src/ tests/

# Training
train:
	python scripts/train_models.py

evaluate:
	python scripts/evaluate.py

# API
run-api:
	python -m src.api.main

demo:
	python scripts/demo.py

# Docker
docker-build:
	docker build -t ticket-classifier .

docker-run:
	docker-compose up -d

docker-stop:
	docker-compose down

# Cleanup
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf build/ dist/ *.egg-info/

# Data pipeline
generate-data:
	python -c "from src.data.synthetic_generator import main; main()"

preprocess:
	python -c "from src.preprocessing.text_processor import main; main()"

# Full pipeline
pipeline:
	python scripts/run_pipeline.py