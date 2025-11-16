from langchain_community.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import WikipediaQueryRun
from langchain_core.prompts import ChatPromptTemplate
from model.llm import llm



report_prompt = ChatPromptTemplate.from_template("""
You are a professional academic writer.

Write a clean, well-structured research report based on the following information.

-------------------
CONTENT:
{content}
-------------------

CITATIONS:
{citations}
-------------------

Format the report as:

1. Title
2. Abstract
3. Main Body (with subheadings)
4. Key Insights
5. Conclusion
6. References (APA format using the citations provided)

Rules:
- Keep it formal and academic.
- Use clear subheadings.
- No unnecessary creativity.
- Make it readable and crisp.
""")

def report_writer_tool(content: str, citations: str) -> str:
    prompt = report_prompt.format(content=content, citations=citations)
    response = llm.invoke(prompt)
    return response.content