import os
import pandas as pd

# Project Root
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

# Dataset Path
DATASET_PATH = os.path.join(PROJECT_ROOT, "datasets", "banking77")

# Read CSV files
train = pd.read_csv(os.path.join(DATASET_PATH, "train.csv"))
test = pd.read_csv(os.path.join(DATASET_PATH, "test.csv"))

print("=" * 50)
print("Banking77 Dataset")
print("=" * 50)

print(f"Training Samples : {len(train)}")
print(f"Test Samples     : {len(test)}")

print("\nColumns:")
print(train.columns.tolist())

print("\nFirst Record:")
print(train.iloc[0])

print("\nUnique Labels:")
print(sorted(train["label_gt"].unique()))

print("\nTotal Labels:")
print(train["label_gt"].nunique())