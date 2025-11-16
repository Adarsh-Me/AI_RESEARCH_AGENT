from tools.report import report_writer_tool

class writeragent:
    def write(self,text:str)->str:
        report_tool = report_writer_tool()
        return report_tool(text)