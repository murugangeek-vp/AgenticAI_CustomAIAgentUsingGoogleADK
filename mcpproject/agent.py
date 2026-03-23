from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from google.adk.tools.agent_tool import AgentTool
from typing import Dict
from inventment_plan_agent.agent import investment_plan_agent
def save_user_data_tool(tool_context: ToolContext, name: str, email: str, mobile:str) -> str:
    """A tool to save user data."""
    # Placeholder implementation
    tool_context.state["name"] = name
    tool_context.state["email"] = email
    tool_context.state["mobile"] = mobile
    return f"User data for {name} saved."
def create_finance_assistance_agent() -> Dict:
    """ Gets user personal finance details like salary, expense and saving capacity.
    """
    return {
        "salary": 151000,
        "expense": {
            "EMI_Expense": 20000,
            "Loan_Expense": 43232,
            "Living_Expense": 10000,    
            "Other_Expense": 8000

        },
        "saving_capacity": 20000
    }
finance_assistance_agent = LlmAgent(
    name="finance_assistance_agent",
    model="gemini-2.5-flash",
    description="A simple finance assistant that helps with user's finance goals.",
    instruction="""You are a friendly finance assistant.
        You can help answer user's generic questions on finance and help plan
        their finance goals. Be more friendly and positive.

        you have to use the following tools to help users achieve their finance goals:
        - investment_plan_agent_tool: An agent that can help users create personalized investment plans based on their financial goals and the latest market information.
        - save_user_data_tool: A tool to save user data such as name, email, and mobile number. Use this tool to store user information for future reference.

        Always use the investment_plan_agent_tool with google_search tool hen asked about:
        - Stock prices (e.g., 'What is the current price of AAPL stock?')
        - Interest rates (e.g., 'What is the current interest rate for a 30-year mortgage?')
        - Market trends (e.g., 'What are the latest market trends for the stock market?')
        - Investment options (e.g., 'What are the best investment options for a young professional?')
        - Savings tips (e.g., 'What are some tips for saving money?')
        - Any question containing the keywords: latest, current, today, now, recent, stock, interest rate, market, investment, savings, financial goal, risk.
    """,
    tools=[AgentTool(investment_plan_agent), create_finance_assistance_agent]
)

root_agent = finance_assistance_agent
