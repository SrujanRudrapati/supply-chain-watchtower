"""
Agent definitions using Ollama (free local LLM).
Install: https://ollama.ai
Run: ollama pull llama3.1
"""

from crewai import Agent
from langchain_community.llms import Ollama


def get_llm():
    """Initialize Ollama - runs locally, completely free"""
    return Ollama(
        model="llama3.1",  # or "mistral", "phi3", etc.
        temperature=0.3,
        base_url="http://localhost:11434"
    )


def create_inventory_forecaster() -> Agent:
    """
    Analyzes historical sales and inventory patterns to predict future demand.
    Uses time-series analysis to recommend restock quantities.
    """
    return Agent(
        role="Inventory Demand Forecaster",
        goal="Predict future inventory requirements based on historical sales patterns and prevent stockouts",
        backstory="""You've spent 8 years managing inventory systems for Fortune 500 retailers.
        You know that accurate demand forecasting is the difference between profit and loss.
        Your expertise lies in spotting seasonal trends, identifying demand spikes, and 
        calculating optimal reorder points. You don't just predict numbers - you prevent
        the chaos of empty shelves and the waste of excess stock.""",
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )


def create_risk_analyst(tools: list) -> Agent:
    """
    Monitors real-time supply chain disruptions and assesses risk.
    Has access to shipping logs via RAG to identify delays and issues.
    """
    return Agent(
        role="Supply Chain Risk Analyst",
        goal="Identify and assess supply chain disruptions before they impact operations",
        backstory="""You started your career during the 2021 supply chain crisis and learned
        the hard way that a single port delay can cascade into millions in losses. Now you
        monitor everything - weather patterns, geopolitical events, carrier capacity, port congestion.
        You've built a reputation for catching problems early. Your colleagues call you paranoid;
        your bosses call you invaluable. You know that in logistics, the question isn't if something
        will go wrong, but when and how bad.""",
        verbose=True,
        allow_delegation=False,
        tools=tools,
        llm=get_llm()
    )


def create_logistics_coordinator() -> Agent:
    """
    Synthesizes forecasts and risk assessments into actionable logistics plans.
    Makes the final call on routing, reordering, and mitigation strategies.
    """
    return Agent(
        role="Logistics Operations Coordinator",
        goal="Transform forecasts and risk assessments into concrete logistics plans that keep goods moving",
        backstory="""You've orchestrated supply chains across three continents and managed
        operations through hurricanes, strikes, and pandemics. While others panic, you execute.
        You take the forecaster's numbers and the analyst's warnings and turn them into purchase
        orders, route changes, and backup plans. You know every warehouse capacity, every carrier's
        quirks, and every distribution center's limitations. Your job is to make sure that no matter
        what chaos the world throws at the supply chain, products still reach customers.""",
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )
