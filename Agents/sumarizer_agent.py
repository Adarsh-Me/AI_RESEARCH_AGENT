from tools.sumarizer import summarize_text_tool

class summarizer_agent:
    def summarizer(self,text:str)->str:
        summarze_tool =  summarize_text_tool
        return summarze_tool(text)