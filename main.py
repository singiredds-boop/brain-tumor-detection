"""
Brain Tumor Detection (MRI)
Category: Deep-Learning | Difficulty: Advanced
Tech: tensorflow,opencv-python,grad-cam,pydicom

Description: U-Net segmentation, EfficientNet transfer learning, and Grad-CAM heatmaps on MRI scans.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ── Configuration ─────────────────────────────────────────
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)


def load_data():
    """TODO: Load your dataset here."""
    # Example: df = pd.read_csv(DATA_DIR / "dataset.csv")
    print("Step 1: Loading data...")
    return None


def preprocess(data):
    """TODO: Clean and preprocess the data."""
    print("Step 2: Preprocessing...")
    return data


def build_model():
    """TODO: Define your model architecture."""
    print("Step 3: Building model...")
    return None


def train(model, data):
    """TODO: Train the model."""
    print("Step 4: Training...")
    return model


def evaluate(model, data):
    """TODO: Evaluate and print metrics."""
    print("Step 5: Evaluating...")
    return {}


def main():
    print(f"{'='*50}")
    print(f"  Brain Tumor Detection (MRI)")
    print(f"{'='*50}\n")

    data = load_data()
    data = preprocess(data)
    model = build_model()
    model = train(model, data)
    metrics = evaluate(model, data)

    print("\n✓ Done! Metrics:", metrics)


if __name__ == "__main__":
    main()
