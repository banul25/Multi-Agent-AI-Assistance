from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

# Knowledge Base Path
KB_PATH = os.path.join(os.path.dirname(__file__), "../../knowledge_base")

# Load PDFs
loader = PyPDFDirectoryLoader(KB_PATH)
documents = loader.load()

print(f"Documents Loaded: {len(documents)}")

# Split into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

print("=" * 50)
print(f"Total Chunks Created: {len(chunks)}")
print("=" * 50)

# Display first 5 chunks
for i, chunk in enumerate(chunks[:5]):
    print(f"\nChunk {i+1}")
    print(chunk.page_content)