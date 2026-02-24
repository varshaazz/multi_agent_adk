from google.adk.tools import google_search

def search_web(query: str) -> str:
    """
    Uses Google Search via ADK to fetch information.
    """
    results = google_search.run(query=query)
    return str(results)