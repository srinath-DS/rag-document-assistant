import os
import chromadb
import google.generativeai as genai
from fastapi import HTTPException
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

# Load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("documents")


def answer_question(document_id: str, question: str):
    """
    Retrieve relevant chunks from ChromaDB and answer using Gemini.
    """

    # Convert question to embedding
    question_embedding = embedding_model.encode(question).tolist()

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3,
        where={"document_id": document_id}
    )

    # No matching chunks found
    if not results["documents"] or len(results["documents"][0]) == 0:
      raise HTTPException(
        status_code=404,
        detail="No relevant information found for this document."
    )

    # Retrieved chunks
    retrieved_chunks = results["documents"][0]

    # Metadata
    metadata = results["metadatas"][0]

    # Combine chunks into context
    context = "\n\n".join(retrieved_chunks)

    # Get first page number
    source_page = metadata[0].get("page", "Unknown")

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided context.

If the answer is not available in the context, reply:
"I couldn't find that information in the uploaded document."

Context:
{context}

Question:
{question}
"""

    try:
         response = model.generate_content(prompt)

    except Exception:
      raise HTTPException(
        status_code=500,
        detail="Failed to generate response from Gemini."
    )

    return {
        "answer": response.text,
        "source": f"Page {source_page}"
    }