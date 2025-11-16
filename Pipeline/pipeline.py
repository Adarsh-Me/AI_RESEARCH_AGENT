from tools.searchtool import duckduckgo_search
from tools.sumarizer import summarize_text_tool
from tools.citation import citation_tool
from tools.report import report_writer_tool
from langchain_core.runnables import RunnableLambda

pipeline = (
    RunnableLambda(lambda x: {"query": x}) |
    RunnableLambda(lambda x: {
        "query": x["query"],
        "search_results": duckduckgo_search.invoke({"query": x["query"]})
    }) |
    RunnableLambda(lambda x: {
        **x,
        "summary": summarize_text_tool.invoke({"text": x["search_results"]})
    }) |
    RunnableLambda(lambda x: {
        **x,
        "citations": citation_tool(text=x["summary"])
    }) |
    RunnableLambda(lambda x: {
        **x,
        "report": report_writer_tool(content=x["summary"], citations=x["citations"])
    })
)
