from crewai import Task
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import FinancialDocumentTool

# Instance of the tool
fd_tool = FinancialDocumentTool()

## Task to verify the document
verify_document = Task(
    description="Analyze the provided document at {file_path} to confirm it is a valid financial report "
                "suitable for investment analysis. Identify the company name, report type, and period covered.",
    expected_output="A confirmation of document validity, company name, and the specific financial period covered.",
    agent=verifier,
    tools=[fd_tool.read_data_tool]
)

## Task to analyze financial performance
analyze_financials = Task(
    description="Conduct a detailed analysis of the financial performance indicators in the document. "
                "Focus on revenue growth, profitability margins, debt levels, and cash flow trends. "
                "Query context: {query}",
    expected_output="A comprehensive financial performance report highlighting key metrics and trends.",
    agent=financial_analyst,
    tools=[fd_tool.read_data_tool],
    context=[verify_document]
)

## Task for risk assessment
assess_risk = Task(
    description="Identify potential financial, operational, and market risks mentioned or implied "
                "in the document. Evaluate the impact of these risks on the company's future performance.",
    expected_output="A structured risk assessment report with identified risks and their potential impact.",
    agent=risk_assessor,
    context=[analyze_financials]
)

## Task for investment recommendations
provide_recommendations = Task(
    description="Based on the financial analysis and risk assessment, provide strategic investment recommendations. "
                "Address the user's specific query: {query}",
    expected_output="A set of clear, justified investment recommendations (e.g., Buy, Hold, Sell) with supporting rationale.",
    agent=investment_advisor,
    context=[analyze_financials, assess_risk]
)