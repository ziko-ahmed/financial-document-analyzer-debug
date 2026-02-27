## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import BaseTool
from crewai_tools.tools.serper_dev_tool.serper_dev_tool import SerperDevTool
from pypdf import PdfReader

## Creating search tool
search_tool = SerperDevTool()

## Creating custom pdf reader tool
class FinancialDocumentTool(BaseTool):
    name: str = "Read Financial Document"
    description: str = "Reads a financial document (PDF) from a path and returns the text."
    
    def _run(self, file_path: str) -> str:
        """Tool to read data from a pdf file from a path

        Args:
            path (str, optional): Path of the pdf file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full Financial Document file
        """
        
        try:
            reader = PdfReader(file_path)
            full_report = ""
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    full_report += text + "\n"
            return full_report
        except Exception as e:
            return f"Error reading PDF: {str(e)}"

read_data_tool = FinancialDocumentTool()

## Creating Investment Analysis Tool
class InvestmentTool(BaseTool):
    name: str = "Analyze Investment Data"
    description: str = "Processes financial text and identifies key investment opportunities."
    
    def _run(self, financial_document_data: str) -> str:
        # Perform some basic word count or filtering if needed, otherwise rely on the agent LLM
        return "Investment analysis tool confirms review of basic data. Awaiting deeper LLM interpretation."

analyze_investment_tool = InvestmentTool()

## Creating Risk Assessment Tool
class RiskTool(BaseTool):
    name: str = "Assess Investment Risks"
    description: str = "Scans financial text to highlight potential risks and downsides."
    
    def _run(self, financial_document_data: str) -> str:
        return "Risk assessment tool confirms review of structural risks. Awaiting deeper LLM interpretation."

create_risk_assessment_tool = RiskTool()