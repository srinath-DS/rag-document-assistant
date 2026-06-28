import chromadb

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection("documents")


def store_chunks(document_id, chunks, embeddings):

    ids = []

    documents = []

    metadatas = []

    for i, chunk in enumerate(chunks):

        ids.append(f"{document_id}_{i}")

        documents.append(chunk["text"])

        metadatas.append({
            "document_id": document_id,
            "page": chunk["page"]
        })

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )