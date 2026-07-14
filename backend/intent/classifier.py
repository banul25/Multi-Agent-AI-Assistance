import os
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.neighbors import KNeighborsClassifier
import joblib

# -----------------------------
# Load Dataset
# -----------------------------
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

DATASET_PATH = os.path.join(
    PROJECT_ROOT,
    "datasets",
    "banking77"
)

train = pd.read_csv(
    os.path.join(DATASET_PATH, "train.csv")
)

# Use text and ground truth labels
texts = train["text"].tolist()
labels = train["label_gt"].tolist()

print("Loading embedding model...")

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Generating embeddings...")

embeddings = model.encode(
    texts,
    show_progress_bar=True
)

print("Training classifier...")

classifier = KNeighborsClassifier(
    n_neighbors=5
)

classifier.fit(
    embeddings,
    labels
)

os.makedirs("models", exist_ok=True)

joblib.dump(
    classifier,
    "models/intent_classifier.pkl"
)

print("\nIntent classifier saved successfully!")