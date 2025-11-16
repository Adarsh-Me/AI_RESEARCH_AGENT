from langchain_community.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import WikipediaQueryRun
from langchain_core.prompts import ChatPromptTemplate
from model.llm import llm

summary_prompt = ChatPromptTemplate.from_template(
    """
    Summarize the following text in clear, concise bullet points.
    Focus only on the main ideas, remove fluff.

    TEXT:
    {text}
    """
)

@tool
def summarize_text_tool(text: str) -> str:
    """Summarizes text using the LLM."""
    prompt = summary_prompt.format(text=text)
    response = llm.invoke(prompt)
    return response.content