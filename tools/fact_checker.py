from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import tool
@tool 

def fact_check(text:str)->str:
    """Fact checks the given text using DuckDuckGo search."""
    search = DuckDuckGoSearchRun()
    results = search.run(text)
    return results