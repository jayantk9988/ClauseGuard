from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


DB_DIR = "chroma_db"


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


vectorstore = Chroma(
    persist_directory=DB_DIR,
    embedding_function=embeddings
)


def retrieve_documents(query, k=3):
    results = vectorstore.similarity_search(
        query,
        k=k
    )

    return results

if __name__ == "__main__":
    results = retrieve_documents(
        "What is a Data Protection Impact Assessment?"
    )

    for result in results:
        print("\n--- RESULT ---")
        print(result.page_content)
        print("SOURCE:", result.metadata)