from pathlib import Path
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
docs = []
for file in (BASE_DIR / "data").glob("*.txt"):
    text = file.read_text(encoding="utf-8")
    docs += splitter.create_documents([text], metadatas=[{"source": file.name}])

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
store = InMemoryVectorStore.from_documents(docs, embeddings)
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

def get_answer(question):
    results = store.similarity_search(question, k=2)
    context = "\n\n".join(d.page_content for d in results)
    prompt = f"""Answer the question using only the context below.
If the answer is not in the context, say "I don't know".

Context:
{context}

Question: {question}"""
    response = llm.invoke(prompt)
    sources = sorted({d.metadata["source"] for d in results})
    return response.content, sources