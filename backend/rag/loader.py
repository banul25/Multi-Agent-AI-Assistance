from langchain_community.document_loaders import PyPDFDirectoryLoader
import os

# Path to knowledge base
KB_PATH = os.path.join(os.path.dirname(__file__), "../../knowledge_base")

loader = PyPDFDirectoryLoader(KB_PATH)

documents = loader.load()

print("=" * 50)
print(f"Total Pages Loaded: {len(documents)}")
print("=" * 50)

for i, doc in enumerate(documents[:5]):
    print(f"\nPage {i+1}")
    print(doc.page_content[:300])