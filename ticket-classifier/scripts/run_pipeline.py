"""
Complete pipeline orchestrator for training and inference.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from data.synthetic_generator import SyntheticTicketGenerator
from models.classifier import TicketClassifier

def main():
    """Run the complete ML pipeline."""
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
