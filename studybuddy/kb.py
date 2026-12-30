
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from studybuddy.loaders import load_all


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def split_docs(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return splitter.split_documents(documents)


def build_index():
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory="./chroma_db"
    )

    if store._collection.count() == 0:
        documents = load_all("data")
        chunks = split_docs(documents)
        store.add_documents(chunks)

    return store


def get_retriever(k=4, search_type="similarity"):
    store = build_index()

    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )
