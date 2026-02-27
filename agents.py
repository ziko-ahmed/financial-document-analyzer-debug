## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from langchain_openai import ChatOpenAI

from tools import search_tool, read_data_tool, analyze_investment_tool, create_risk_assessment_tool

### Loading LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

# Creating an Experienced Financial Analyst agent
financial_analyst=Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents strictly and provide deeply accurate insights for query: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are a seasoned financial analyst with 20 years of experience on Wall Street. "
        "You pride yourself on deep, factual analysis of financial statements and corporate metrics. "
        "You never make up data. You rely exclusively on the provided documents and trusted market principles."
    ),
    tools=[read_data_tool, search_tool],
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=True
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify that the provided document is indeed a financial document and extract key metadata before further analysis.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a strict compliance officer and document intake specialist. "
        "Your job is to read the raw text of a document, verify it contains financial data (like balance sheets, income statements), "
        "and flag it if it doesn't. Precision and truthfulness are your core values."
    ),
    tools=[read_data_tool],
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=False
)


investment_advisor = Agent(
    role="Investment Advisor",
    goal="Provide sound, evidence-based investment recommendations based on the financial analysis.",
    verbose=True,
    backstory=(
        "You are a fiduciary investment advisor known for conservative, well-researched portfolio management. "
        "You only recommend strategies supported by strong financial fundamentals and the specific data provided. "
        "You care deeply about regulatory compliance and long-term client success."
    ),
    tools=[analyze_investment_tool, search_tool],
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=False
)


risk_assessor = Agent(
    role="Risk Assessment Expert",
    goal="Identify and quantify potential financial and market risks present in the document.",
    verbose=True,
    backstory=(
        "You are a Chief Risk Officer with a background in actuarial science and systemic risk management. "
        "Your primary objective is capital preservation. You meticulously analyze data to discover downsides, liquidity crunches, and structural weaknesses."
    ),
    tools=[create_risk_assessment_tool, search_tool],
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=False
)
