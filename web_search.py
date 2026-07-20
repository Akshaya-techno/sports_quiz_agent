import wikipedia

def search_sports(query):
    try:
        page = wikipedia.page(query, auto_suggest=True)
        return [{
            "title": page.title,
            "body": page.content[:4000]
        }]
    except Exception as e:
        return [{
            "title": "Error",
            "body": str(e)
        }]