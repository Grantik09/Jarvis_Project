import chromadb

from sentence_transformers import (
    SentenceTransformer
)


client = chromadb.PersistentClient(
    path="memory/chroma_db"
)

collection = client.get_or_create_collection(
    name="jarvis_memory"
)

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def store_memory(text):

    embedding = embedding_model.encode(
        text
    ).tolist()

    memory_id = str(
        collection.count() + 1
    )

    collection.add(

        ids=[memory_id],

        documents=[text],

        embeddings=[embedding],
        
        metadatas=[{"category": "general"}
]
    )


def search_memory(query, n_results=3):

    query_embedding = embedding_model.encode(
        query
    ).tolist()

    results = collection.query(

        query_embeddings=[query_embedding],

        n_results=n_results
    )

    return results["documents"][0]


def get_relevant_context(
    query
):

    results = search_memory(
        query,
        n_results=3
    )

    return "\n".join(results)