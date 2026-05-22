"""
Agent definitions for the supply chain watchtower.
Each agent has a specific role in the logistics pipeline.
"""

from crewai import Agent
from langchain_anthropic import ChatAnthropic
import os


def get_llm():
    """Initialize Claude model for all agents"""
    return ChatAnthropic(
        model="claude-sonnet-4-5-20241022",
        anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
        temperature=0.3
    )


def create_inventory_forecaster() -> Agent:
    """Forecaster agent - predicts demand from historical patterns"""
    return Agent(
        role="Inventory Demand Forecaster",
        goal="Predict future inventory requirements based on historical sales patterns and prevent stockouts",
        backstory="""You've managed inventory systems for major retailers for 8 years. 
        You're good at spotting trends and know that running out of stock costs more than 
        holding a bit extra. Your forecasts keep warehouses stocked without overspending.""",
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )


def create_risk_analyst(tools: list) -> Agent:
    # Risk analyst monitors shipping disruptions and supplier issues
    return Agent(
        role="Supply Chain Risk Analyst",
        goal="Identify and assess supply chain disruptions before they impact operations",
        backstory="""Started during the 2021 mess when ports were jammed for months. Now you 
        track everything that could go wrong - weather, strikes, carrier delays, supplier problems. 
        Catching issues early saves millions.""",
        verbose=True,
        allow_delegation=False,
        tools=tools,
        llm=get_llm()
    )


def create_logistics_coordinator() -> Agent:
    """Coordinator - turns analysis into actual logistics decisions"""
    return Agent(
        role="Logistics Operations Coordinator",
        goal="Transform forecasts and risk assessments into concrete logistics plans that keep goods moving",
        backstory="""You've run operations across multiple continents. When problems hit, 
        you don't panic - you reroute, reorder, and execute. You know which carriers are reliable, 
        which warehouses have space, and how to keep products flowing no matter what breaks.""",
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )
