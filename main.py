"""
Main orchestration for the Autonomous Supply Chain Watchtower.
Runs the multi-agent workflow: forecasting -> risk analysis -> coordination.
"""

import os
from dotenv import load_dotenv
from crewai import Crew, Process
from agents import create_inventory_forecaster, create_risk_analyst, create_logistics_coordinator
from tasks import create_forecasting_task, create_risk_analysis_task, create_coordination_task
from rag_tools import rag_system, query_shipping_logs


def initialize_system():
    """Load environment and set up RAG database"""
    load_dotenv()
    
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise ValueError(
            "ANTHROPIC_API_KEY not found. Copy .env.example to .env and add your API key."
        )
    
    print("Initializing RAG system with shipping logs...")
    rag_system.initialize()
    print("System ready.\n")


def run_analysis():
    """Execute the supply chain analysis workflow"""
    
    # Create agents
    forecaster = create_inventory_forecaster()
    risk_analyst = create_risk_analyst(tools=[query_shipping_logs])
    coordinator = create_logistics_coordinator()
    
    # Set up tasks - each one feeds into the next
    forecast_task = create_forecasting_task(forecaster)
    risk_task = create_risk_analysis_task(risk_analyst)
    coordination_task = create_coordination_task(coordinator)
    
    # TODO: might want to make this parallel at some point for speed
    risk_task.context = [forecast_task]
    coordination_task.context = [forecast_task, risk_task]
    
    # Assemble the crew
    crew = Crew(
        agents=[forecaster, risk_analyst, coordinator],
        tasks=[forecast_task, risk_task, coordination_task],
        process=Process.sequential,
        verbose=2
    )
    
    print("\n" + "="*70)
    print("SUPPLY CHAIN WATCHTOWER - ANALYSIS STARTING")
    print("="*70 + "\n")
    
    result = crew.kickoff()
    
    print("\n" + "="*70)
    print("ANALYSIS COMPLETE")
    print("="*70 + "\n")
    
    return result


def main():
    try:
        initialize_system()
        result = run_analysis()
        
        print("\n### FINAL LOGISTICS PLAN ###\n")
        print(result)
        
    except Exception as e:
        print(f"\nError during execution: {e}")
        raise


if __name__ == "__main__":
    main()
