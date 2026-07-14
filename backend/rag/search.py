import os

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# -----------------------------
# Project Paths
# -----------------------------
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

VECTOR_PATH = os.path.join(
    PROJECT_ROOT,
    "vectorstore",
    "faiss_index"
)

# -----------------------------
# Load Embedding Model
# -----------------------------
print("Loading embeddings...")

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={
        "local_files_only": True
    }
)

print("Embeddings loaded.")

print("Loading FAISS...")

db = FAISS.load_local(
    VECTOR_PATH,
    embedding,
    allow_dangerous_deserialization=True
)

print("FAISS loaded.")

# -----------------------------
# Search Function
# -----------------------------
def search(query, k=3):

    docs = db.similarity_search(query, k=k)

    return "\n\n".join([doc.page_content for doc in docs])


# -----------------------------
# Test
# -----------------------------
if __name__ == "__main__":

    while True:

        query = input("\nAsk a question (exit to quit): ")

        if query.lower() == "exit":
            break

        print("\n")
        print(search(query))