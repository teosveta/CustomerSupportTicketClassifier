#!/usr/bin/env python3
"""
Ticket Classifier Project Structure Generator
Automatically creates the complete directory structure and files for the ticket-classifier project.
"""

import os
from pathlib import Path
from typing import Dict, List


class ProjectGenerator:
    def __init__(self, base_dir: str = "ticket-classifier"):
        self.base_dir = Path(base_dir)
        self.created_files = []
        self.created_dirs = []

    def create_directory_structure(self):
        """Create all directories in the project structure."""
        directories = [
            "src/data",
            "src/preprocessing",
            "src/models",
            "src/api/routes",
            "src/api/models",
            "src/utils",
            "scripts",
            "frontend",
            "data",
            "models",
            "tests",
            "deployment",
            "docs",
            "logs"
        ]

        for directory in directories:
            dir_path = self.base_dir / directory
            dir_path.mkdir(parents=True, exist_ok=True)
            self.created_dirs.append(str(dir_path))
            print(f"✅ Created directory: {dir_path}")

    def create_file(self, file_path: str, content: str = ""):
        """Create a file with optional content."""
        full_path = self.base_dir / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)

        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)

        self.created_files.append(str(full_path))
        print(f"📄 Created file: {full_path}")

    def generate_project_files(self):
        """Generate all project files with basic structure."""

        # Root level files
        files_to_create = {
            "README.md": "# Ticket Classifier\n\nComprehensive documentation for the ticket classification system.\n",

            "requirements.txt": """# Core dependencies
fastapi>=0.104.1
uvicorn[standard]>=0.24.0
pydantic>=2.5.0
numpy>=1.24.0
pandas>=2.1.0
scikit-learn>=1.3.0
transformers>=4.35.0
torch>=2.1.0
python-dotenv>=1.0.0
pytest>=7.4.0
black>=23.0.0
flake8>=6.0.0
""",

            "setup.py": """from setuptools import setup, find_packages

setup(
    name="ticket-classifier",
    version="1.0.0",
    description="AI-powered ticket classification system",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "fastapi>=0.104.1",
        "uvicorn[standard]>=0.24.0",
        "scikit-learn>=1.3.0",
        "transformers>=4.35.0",
    ],
)
""",

            ".env.example": """# Environment Configuration
DEBUG=True
API_HOST=0.0.0.0
API_PORT=8000
MODEL_PATH=./models/
LOG_LEVEL=INFO
DATABASE_URL=sqlite:///./tickets.db
""",

            ".gitignore": """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/
.env

# Models and data
*.pkl
*.joblib
/models/*.bin
/data/*.csv
/logs/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
""",

            "Dockerfile": """FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
""",

            "docker-compose.yml": """version: '3.8'

services:
  ticket-classifier:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DEBUG=True
    volumes:
      - ./data:/app/data
      - ./models:/app/models
      - ./logs:/app/logs
""",

            "Makefile": """# Ticket Classifier Build Automation

.PHONY: install test lint format run docker-build docker-run clean

install:
	pip install -r requirements.txt

test:
	pytest tests/ -v

lint:
	flake8 src/
	black --check src/

format:
	black src/
	isort src/

run:
	python scripts/run_pipeline.py

docker-build:
	docker-compose build

docker-run:
	docker-compose up

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -name "*.pyc" -delete
""",
        }

        # Create root level files
        for file_path, content in files_to_create.items():
            self.create_file(file_path, content)

        # Source code files
        src_files = {
            "src/data/synthetic_generator.py": """\"\"\"
Realistic ticket generator for creating 10K+ synthetic support tickets.
\"\"\"

import random
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict

class SyntheticTicketGenerator:
    def __init__(self):
        self.categories = ['Technical', 'Billing', 'General', 'Bug Report', 'Feature Request']
        self.urgency_levels = ['Low', 'Medium', 'High', 'Critical']

    def generate_tickets(self, count: int = 10000) -> pd.DataFrame:
        \"\"\"Generate synthetic support tickets.\"\"\"
        # Implementation for ticket generation
        pass
""",

            "src/preprocessing/text_processor.py": """\"\"\"
Advanced NLP preprocessing for ticket text analysis.
\"\"\"

import re
import nltk
from typing import List, str

class TextProcessor:
    def __init__(self):
        self.stop_words = set()

    def preprocess_text(self, text: str) -> str:
        \"\"\"Clean and preprocess ticket text.\"\"\"
        # Implementation for text preprocessing
        pass

    def extract_features(self, text: str) -> Dict:
        \"\"\"Extract relevant features from ticket text.\"\"\"
        pass
""",

            "src/models/classifier.py": """\"\"\"
Multi-algorithm ML models for ticket classification.
\"\"\"

from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import MultinomialNB

class TicketClassifier:
    def __init__(self, model_type: str = 'random_forest'):
        self.model_type = model_type
        self.model = None

    def train(self, X, y):
        \"\"\"Train the classification model.\"\"\"
        pass

    def predict(self, X):
        \"\"\"Make predictions on new tickets.\"\"\"
        pass
""",

            "src/models/urgency_scorer.py": """\"\"\"
Intelligent urgency scoring system for tickets.
\"\"\"

import numpy as np
from typing import Dict, float

class UrgencyScorer:
    def __init__(self):
        self.urgency_keywords = {
            'critical': 4,
            'urgent': 3,
            'important': 2,
            'normal': 1
        }

    def calculate_urgency_score(self, ticket_text: str, metadata: Dict) -> float:
        \"\"\"Calculate urgency score based on text and metadata.\"\"\"
        pass
""",

            "src/api/main.py": """\"\"\"
FastAPI application for ticket classification API.
\"\"\"

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Ticket Classifier API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Ticket Classifier API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
""",

            "src/api/routes/classification.py": """\"\"\"
Classification endpoints for the API.
\"\"\"

from fastapi import APIRouter, Depends
from src.api.models.schemas import TicketInput, ClassificationResponse

router = APIRouter(prefix="/classify", tags=["classification"])

@router.post("/ticket", response_model=ClassificationResponse)
async def classify_ticket(ticket: TicketInput):
    \"\"\"Classify a support ticket.\"\"\"
    # Implementation for ticket classification
    pass
""",

            "src/api/models/schemas.py": """\"\"\"
Pydantic data models for API requests and responses.
\"\"\"

from pydantic import BaseModel
from typing import Optional, List

class TicketInput(BaseModel):
    title: str
    description: str
    user_id: Optional[str] = None
    metadata: Optional[dict] = {}

class ClassificationResponse(BaseModel):
    category: str
    confidence: float
    urgency_score: float
    recommended_assignee: Optional[str] = None
""",

            "src/utils/config.py": """\"\"\"
Configuration management for the application.
\"\"\"

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Configuration
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", 8000))
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"

    # Model Configuration
    MODEL_PATH = Path(os.getenv("MODEL_PATH", "./models/"))

    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

config = Config()
""",

            "scripts/run_pipeline.py": """\"\"\"
Complete pipeline orchestrator for training and inference.
\"\"\"

import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from data.synthetic_generator import SyntheticTicketGenerator
from models.classifier import TicketClassifier

def main():
    \"\"\"Run the complete ML pipeline.\"\"\"
    print("🚀 Starting Ticket Classifier Pipeline...")

    # Generate synthetic data
    generator = SyntheticTicketGenerator()
    print("📊 Generating synthetic tickets...")

    # Train models
    classifier = TicketClassifier()
    print("🤖 Training classification model...")

    print("✅ Pipeline completed successfully!")

if __name__ == "__main__":
    main()
""",

            "frontend/dashboard.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ticket Classifier Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; }
        .header { background: #2c3e50; color: white; padding: 20px; border-radius: 8px; }
        .dashboard { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 20px; }
        .card { background: white; border: 1px solid #ddd; border-radius: 8px; padding: 20px; }
    </style>
</head>
<body>
    <div class="header">
        <h1>🎫 Ticket Classifier Dashboard</h1>
        <p>Real-time monitoring and analytics</p>
    </div>

    <div class="dashboard">
        <div class="card">
            <h3>Classification Stats</h3>
            <p>Tickets processed today: <span id="processed">0</span></p>
        </div>

        <div class="card">
            <h3>Model Performance</h3>
            <p>Accuracy: <span id="accuracy">--</span>%</p>
        </div>
    </div>
</body>
</html>
"""
        }

        # Create source code files
        for file_path, content in src_files.items():
            self.create_file(file_path, content)

        # Create empty __init__.py files for Python packages
        init_files = [
            "src/__init__.py",
            "src/data/__init__.py",
            "src/preprocessing/__init__.py",
            "src/models/__init__.py",
            "src/api/__init__.py",
            "src/api/routes/__init__.py",
            "src/api/models/__init__.py",
            "src/utils/__init__.py"
        ]

        for init_file in init_files:
            self.create_file(init_file, "")

    def generate_summary(self):
        """Print a summary of created files and directories."""
        print("\n" + "=" * 60)
        print("🎉 PROJECT SETUP COMPLETE!")
        print("=" * 60)
        print(f"📁 Created {len(self.created_dirs)} directories")
        print(f"📄 Created {len(self.created_files)} files")
        print(f"🏠 Project root: {self.base_dir.absolute()}")

        print("\n🚀 NEXT STEPS:")
        print("1. cd ticket-classifier")
        print("2. python -m venv venv")
        print("3. source venv/bin/activate  # (or venv\\Scripts\\activate on Windows)")
        print("4. pip install -r requirements.txt")
        print("5. python scripts/run_pipeline.py")

        print("\n💡 AUTOMATION TIP:")
        print("Consider creating a setup script that runs steps 2-4 automatically!")


def main():
    """Main function to generate the project structure."""
    generator = ProjectGenerator()

    print("🏗️  Generating Ticket Classifier Project Structure...")
    print("-" * 50)

    # Create directories
    generator.create_directory_structure()

    print("\n📝 Creating project files...")
    print("-" * 50)

    # Create files
    generator.generate_project_files()

    # Show summary
    generator.generate_summary()


if __name__ == "__main__":
    main()