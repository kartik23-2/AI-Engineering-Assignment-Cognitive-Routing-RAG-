from langchain_core.tools import tool


@tool
def mock_searxng_search(query: str) -> str:
    """Return a mocked search result string for the given query."""

    query = query.lower()

    if "crypto" in query:
        return "Bitcoin hits new all-time high."

    if "ai" in query:
        return "OpenAI launches advanced reasoning model."

    if "market" in query:
        return "Federal Reserve hints at rate cuts."

    return "No major news found."
