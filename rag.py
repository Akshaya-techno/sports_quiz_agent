from web_search import search_sports
from vector_store import add_documents, search_documents


def retrieve_context(query):
    docs = search_sports(query)

    add_documents(docs)

    context = search_documents(query)

    return "\n".join(context)