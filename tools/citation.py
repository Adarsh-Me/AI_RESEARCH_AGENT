from langchain_community.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import WikipediaQueryRun
from langchain_core.prompts import ChatPromptTemplate
from model.llm import llm


citation_prompt_template = ChatPromptTemplate.from_template("""
Extract all references or sources mentioned in this text
and convert them into **APA formatted citations**.

If no citations exist, infer the closest possible citation
based on context.

TEXT:
{text}
""")

def citation_tool(text: str) -> str:
    prompt = citation_prompt_template.format(text=text)
    result = llm.invoke(prompt)
    return result.content