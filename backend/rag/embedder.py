import os
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Knowledge Base Path
KB_PATH = os.path.join(os.path.dirname(__file__), "../../knowledge_base")

# Vector Store Path
VECTOR_DB_PATH = os.path.join(os.path.dirname(__file__), "../vectorstore/faiss_index")

# Load PDFs
loader = PyPDFDirectoryLoader(KB_PATH)
documents = loader.load()

print(f"Loaded {len(documents)} documents")

# Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks")

# Load embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Generating embeddings...")

# Create FAISS vector store
vectorstore = FAISS.from_documents(
    chunks,
    embedding_model
)

# Save FAISS index
vectorstore.save_local(VECTOR_DB_PATH)

print("✅ FAISS Vector Store Created Successfully!")
