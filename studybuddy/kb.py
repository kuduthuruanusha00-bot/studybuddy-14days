
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings


def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=80
    )

    chunks = splitter.split_documents(docs)
    return chunks


def get_embeddings():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings
from langchain_chroma import Chroma
from studybuddy.loaders import load_all

PERSIST_DIRECTORY = "./chroma_db"


def build_index():
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=PERSIST_DIRECTORY,
    )

    # Add documents only if the database is empty
    if not store.get(limit=1)["ids"]:
        documents = load_all("data")
        chunks = split_docs(documents)
        store.add_documents(chunks)
        print(f"Added {len(chunks)} chunks to Chroma.")
    else:
        print("Knowledge base already exists.")

    return store


def get_retriever(k=4, search_type="similarity"):
    store = build_index()

    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )