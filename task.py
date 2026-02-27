from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import search_tool, read_data_tool, analyze_investment_tool, create_risk_assessment_tool

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description="Analyze the provided financial document to answer the user's query: {query}. "
                "Extract key financial metrics, highlight important trends, and provide a clear summary "
                "of the entity's financial health based solely on the data provided.",

    expected_output="""A comprehensive financial analysis report including:
- Executive summary of financial health
- Key financial metrics and their implications
- Clear answers to the specific user query
- Actionable insights based purely on the document's data.""",

    agent=financial_analyst,
    tools=[read_data_tool, search_tool],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="Based on the financial analysis and the user's query: {query}, provide strategic investment advice. "
                "Identify potential investment opportunities or areas to avoid, citing specific data from the report.",

    expected_output="""A precise investment advisory report including:
- Clear buy/hold/sell recommendations if applicable
- Justification based on financial fundamentals
- Long-term vs short-term outlook
- Potential market catalysts identified in the document""",

    agent=investment_advisor,
    tools=[analyze_investment_tool, search_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="Evaluate the financial document and the user's query: {query} to discover operational, market, and credit risks. "
                "Quantify these risks where possible and strictly avoid speculation.",

    expected_output="""A detailed risk assessment report detailing:
- Primary operational and financial risks
- Market risks and external threats
- Recommended hedging and mitigation strategies
- Assessment of the firm's liquidity and solvency""",

    agent=risk_assessor,
    tools=[create_risk_assessment_tool, search_tool],
    async_execution=False,
)

    
verification = Task(
    description="Read the incoming document to verify it contains valid financial data (e.g., balance sheets, income statements). "
                "Extract the company name, reporting period, and document type early on.",

    expected_output="""A short verification report stating:
- Document authenticity and type
- Company name and reporting period (if found)
- A flag (Pass/Fail) indicating if the text qualifies as a financial document.""",

    agent=verifier,
    tools=[read_data_tool],
    async_execution=False
)