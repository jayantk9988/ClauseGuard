
from pathlib import Path

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


DATA_DIR = "data"
DB_DIR = "chroma_db"


def ingest_documents(data_dir=DATA_DIR, db_dir=DB_DIR):

    # Step 1: Validate the data directory
    data_path = Path(data_dir)

    if not data_path.is_dir():
        raise FileNotFoundError(
            f"Data directory not found: {data_path}"
        )

    # Step 2: Load PDF documents
    loader = PyPDFDirectoryLoader(str(data_path))
    documents = loader.load()

    if not documents:
        raise ValueError(
            "No PDF documents found in the data folder."
        )

    # Step 3: Split documents into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    # Step 4: Initialize embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Step 5: Store chunks in ChromaDB
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=db_dir
    )

    print(
        f"Ingestion complete. Created {len(chunks)} chunks."
    )

    return len(chunks)


# Execute ingestion only when this file is run directly
if __name__ == "__main__":
    ingest_documents()
