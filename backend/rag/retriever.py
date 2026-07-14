import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Path to FAISS index
VECTOR_DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "../vectorstore/faiss_index"
)

# Load embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS
vectorstore = FAISS.load_local(
    VECTOR_DB_PATH,
    embedding_model,
    allow_dangerous_deserialization=True
)

print("=" * 60)
print("TechMart Semantic Search")
print("=" * 60)

while True:
    query = input("\nAsk a question (type 'exit' to quit): ")

    if query.lower() == "exit":
        break

    docs = vectorstore.similarity_search(query, k=3)

    print("\nTop Results\n")

    for i, doc in enumerate(docs):
        print(f"Result {i+1}")
        print("-" * 40)
        print(doc.page_content)
        print()