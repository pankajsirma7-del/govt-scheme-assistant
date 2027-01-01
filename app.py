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

# Step 5: answer using Groq
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

while True:
    question = input("\nAsk a question (or type exit): ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    results = store.similarity_search(question, k=2)
    context = "\n\n".join(d.page_content for d in results)

    prompt = f"""Answer the question using only the context below.
If the answer is not in the context, say "I don't know".

Context:
{context}

Question: {question}"""

    response = llm.invoke(prompt)
    print("\nAnswer:", response.content)
    print("Sources:", ", ".join(sorted({d.metadata["source"] for d in results})))