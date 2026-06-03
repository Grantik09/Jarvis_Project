import chromadb

from sentence_transformers import (
    SentenceTransformer
)

client = chromadb.PersistentClient(
    path="knowledge/chroma_db"
)

collection = client.get_or_create_collection(
    "jarvis_docs"
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def add_document(
    doc_id,
    text
):

    embedding = model.encode(
        text
    ).tolist()

    collection.add(

        ids=[doc_id],

        documents=[text],

        embeddings=[embedding]
    )