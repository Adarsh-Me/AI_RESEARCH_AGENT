from tools.fact_checker import fact_check

class fact_checker_agent:
    def fact(self,text:str)->str:
        tool = fact_check()
        return  tool(text)