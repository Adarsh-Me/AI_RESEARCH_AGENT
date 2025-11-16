from langchain_community.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import WikipediaQueryRun

@tool
def duckduckgo_search(query: str) -> str:
    """Searches DuckDuckGo for the given query and returns the results."""
    search = DuckDuckGoSearchRun()
    return search.run(query)

@tool
def WikipediaQueryRun(query: str) -> str:
    """Searches Wikipedia for the given query and returns the summary."""
    wiki = WikipediaQueryRun()
    return wiki.run(query)
