from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEmbeddings

# Step 3: read and split the files
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)

docs = []
for file in Path("data").glob("*.txt"):
    text = file.read_text(encoding="utf-8")
    docs += splitter.create_documents([text], metadatas=[{"source": file.name}])

print("Total chunks:", len(docs))

# Step 4: create embeddings and search
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
store = InMemoryVectorStore.from_documents(docs, embeddings)

question = input("Ask a question: ")
for d in store.similarity_search(question, k=2):
    print("\n---", d.metadata["source"], "---")
    print(d.page_content)