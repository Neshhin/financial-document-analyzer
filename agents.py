import os
from dotenv import load_dotenv
from crewai import Agent
from tools import FinancialDocumentTool
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_llm():
    """Returns only the Gemini LLM as requested."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY is missing in .env")
        # Fallback to mock if key is missing just to prevent crash, but user wants real Gemini
        if os.getenv("FORCE_MOCK") == "true":
            from langchain_community.chat_models.fake import FakeMessagesListChatModel
            from langchain_core.messages import AIMessage
            return FakeMessagesListChatModel(responses=[AIMessage(content="Mock response")])
    
    print("INFO: Initializing Gemini LLM (gemini-2.5-flash).")
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", 
        google_api_key=api_key,
        temperature=0.2
    )

# Initialize LLM
llm = get_llm()

# Instance of the tool
fd_tool = FinancialDocumentTool()

# Creating an Experienced Financial Analyst agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Provide accurate, data-driven financial analysis and insights based on the provided documents.",
    verbose=True,
    memory=False,
    backstory=(
        "You are a highly experienced Senior Financial Analyst with a background in "
        "equity research and corporate finance. You excel at distilling complex financial "
        "data into clear, actionable insights and identifying key performance drivers."
    ),
    tools=[fd_tool.read_data_tool],
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=False
)

# Creating a document verifier agent
verifier = Agent(
    role="Compliance & Document Specialist",
    goal="Verify the authenticity and relevance of financial documents to ensure they meet analysis standards.",
    verbose=True,
    memory=False,
    backstory=(
        "You have years of experience in financial compliance. Your job is to ensure "
        "that the documents provided are indeed financial reports and contain the "
        "necessary data for a thorough analysis. You are meticulous and detail-oriented."
    ),
    tools=[fd_tool.read_data_tool],
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=False
)

investment_advisor = Agent(
    role="Strategic Investment Advisor",
    goal="Develop robust investment strategies and recommendations based on financial analysis and market trends.",
    verbose=True,
    backstory=(
        "You are a seasoned investment advisor known for your conservative yet "
        "growth-oriented approach. You take the analysis from experts and translate "
        "it into clear investment strategies, considering both risk and reward."
    ),
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=False
)

risk_assessor = Agent(
    role="Risk Management Expert",
    goal="Identify and quantify potential financial and operational risks associated with the investment.",
    verbose=True,
    backstory=(
        "With a background in actuarial science and risk management, you are an expert "
        "at identifying 'black swan' events and assessing the downside risk of any "
        "investment. You provide a balanced view on potential pitfalls."
    ),
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=False
)
