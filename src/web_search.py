# from ddgs import DDGS
# from langchain.tools import tool

from dotenv import load_dotenv
from langchain_tavily import TavilySearch

# @tool
# def web_search(query: str) -> list:
#     """Araçlar hakkında internette araştırma yapar."""

#     results = DDGS(timeout=15).text(
#         query,
#         region="tr-tr",
#         max_results=5,
#         backend="auto"
#     )

#     return results

from dotenv import load_dotenv
from langchain_tavily import TavilySearch

load_dotenv()

web_search = TavilySearch(
    max_results=5,
    search_depth="basic",
    include_answer=False,
    include_raw_content=False
)

