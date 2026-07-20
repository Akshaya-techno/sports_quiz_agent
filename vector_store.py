import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="sports_knowledge"
)

def add_documents(documents):

    for i, doc in enumerate(documents):

        collection.add(
            documents=[doc["body"]],
            ids=[str(i)],
            metadatas=[
                {
                    "title": doc["title"]
                }
            ]
        )


def search_documents(query):

    results = collection.query(
        query_texts=[query],
        n_results=2
    )

    return results["documents"][0]