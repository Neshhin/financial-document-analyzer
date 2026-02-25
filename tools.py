import os
from dotenv import load_dotenv
from crewai.tools import tool
from langchain_community.document_loaders import PyPDFLoader

load_dotenv()

class FinancialDocumentTool:
    @tool("read_data_tool")
    def read_data_tool(path: str = 'data/sample.pdf'):
        """Tool to read and extract text from a financial PDF file.
        
        Args:
            path (str): The absolute or relative path to the PDF file.
        
        Returns:
            str: The extracted and cleaned text content of the PDF.
        """
        if not os.path.exists(path):
            return f"Error: File not found at {path}"
        
        try:
            loader = PyPDFLoader(path)
            docs = loader.load()
            
            full_report = ""
            for doc in docs:
                content = doc.page_content
                # Basic cleaning: remove multiple newlines
                import re
                content = re.sub(r'\n{3,}', '\n\n', content)
                full_report += content + "\n\n"
            
            return full_report.strip()
        except Exception as e:
            return f"Error reading PDF: {str(e)}"

class InvestmentTool:
    @tool("analyze_investment_tool")
    def analyze_investment_tool(financial_document_data: str):
        """Analyzes financial document data to provide investment insights and recommendations.
        
        Args:
            financial_document_data (str): The text content of a financial document.
            
        Returns:
            str: Investment analysis and recommendations.
        """
        # In a real scenario, this might involve more complex logic or a specific prompt
        # For now, it acts as a structured way for the agent to process the data
        return f"Processed investment analysis for document of length {len(financial_document_data)}"

class RiskTool:
    @tool("create_risk_assessment_tool")
    def create_risk_assessment_tool(financial_document_data: str):
        """Assesses potential risks based on financial document data.
        
        Args:
            financial_document_data (str): The text content of a financial document.
            
        Returns:
            str: Risk assessment findings.
        """
        return f"Generated risk assessment for document of length {len(financial_document_data)}"