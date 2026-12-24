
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


def retrieve_documents(query: str, k: int = 3):

    # Step 1: Validate query
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query must be a non-empty string.")

    # Step 2: Validate k
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError("k must be a positive integer.")

    # Step 3: Retrieve relevant documents
    results = vectorstore.similarity_search_with_score(
        query.strip(),
        k=k
    )

    return results


if __name__ == "__main__":

    results = retrieve_documents(
        "What is a Data Protection Impact Assessment?",
        k=3
    )
    for document, score in results:

        print("\n--- RESULT ---")
        print(document.page_content)

        print("SOURCE:", document.metadata)
        print("SCORE:", score)