from tools.searchtool import duckduckgo_search , WikipediaQueryRun

class SearchduckAgent:
    def search(self, query: str) -> str:
        search_tool = duckduckgo_search()
        return search_tool(query)
    

class wikipediaAgent:
    def wiki(self,query:str)->str:
        wiki_tool = WikipediaQueryRun()
        return wiki_tool(query)