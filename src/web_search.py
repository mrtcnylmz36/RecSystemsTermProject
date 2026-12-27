from ddgs import DDGS
from langchain.tools import tool


@tool
def web_search(query: str) -> list:
    """Araçlar hakkında internette araştırma yapar."""

    results = DDGS(timeout=15).text(
        query,
        region="tr-tr",
        max_results=5,
        backend="auto"
    )

    return results

