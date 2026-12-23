
import os

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from retrieval import retrieve_documents
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

# Define the prompt
prompt = ChatPromptTemplate.from_template("""
You are ClauseGuard, an AI compliance document assistant.

Answer the user's question using ONLY the provided context.

Rules:
1. Do not invent information.
2. If the context does not contain sufficient evidence,
   clearly state that you cannot answer confidently.
3. Explain the answer in simple language.
4. Cite supporting passages using their source labels,
   such as [Source 1].
5. Do not make unsupported legal or compliance claims.

Context:
{context}

Question:
{question}

Answer:
""")


# Create the RAG chain
rag_chain = prompt | llm | StrOutputParser()


def answer_question(question, k=4):

    # Step 1: Retrieve relevant documents
    documents = retrieve_documents(question, k=k)

    if not documents:
        return {
            "answer": "I could not find relevant documents.",
            "sources": []
        }

    # Step 2: Prepare context and source information
    context_parts = []
    sources = []

    for index, doc in enumerate(documents, start=1):

        metadata = doc.metadata

        source = metadata.get("source", "Unknown")
        page = metadata.get("page", "Unknown")

        context_parts.append(
            f"[Source {index}]\n"
            f"Document: {source}\n"
            f"Page: {page}\n"
            f"Content: {doc.page_content}"
        )

        sources.append({
            "source": source,
            "page": page,
            "content": doc.page_content
        })

    context = "\n\n".join(context_parts)

    # Step 3: Generate answer using retrieved context
    answer = rag_chain.invoke({
        "context": context,
        "question": question
    })

    # Step 4: Return answer and sources
    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    question = input("Ask ClauseGuard: ")

    response = answer_question(question)

    print("\n--- CLAUSEGUARD ANSWER ---")
    print(response["answer"])

    print("\n--- SOURCES ---")

    for source in response["sources"]:
        print(source["source"], "| Page:", source["page"])
  