import os
import joblib
from sentence_transformers import SentenceTransformer

# -----------------------------
# Project Paths
# -----------------------------
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

MODEL_PATH = os.path.join(
    PROJECT_ROOT,
    "models",
    "intent_classifier.pkl"
)

# -----------------------------
# Load Classifier
# -----------------------------
classifier = joblib.load(MODEL_PATH)

# -----------------------------
# Load Embedding Model
# -----------------------------
print("Loading embedding model...")

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# -----------------------------
# Prediction Function
# -----------------------------
def predict_intent(query):
    embedding = embedding_model.encode([query])
    prediction = classifier.predict(embedding)[0]
    return int(prediction)

# -----------------------------
# Run only when executed directly
# -----------------------------
if __name__ == "__main__":

    print("=" * 50)
    print("Intent Prediction")
    print("=" * 50)

    while True:

        query = input("\nEnter your query (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        label = predict_intent(query)

        print("\nPredicted Label:", label)