"""
Task definitions for the supply chain analysis workflow.
Tasks are executed sequentially: forecasting -> risk analysis -> coordination.
"""

from crewai import Task
from agents import create_inventory_forecaster, create_risk_analyst, create_logistics_coordinator
from rag_tools import query_shipping_logs
import pandas as pd
from data import INVENTORY_HISTORY, WAREHOUSE_DATA


def prepare_forecast_context():
    """Convert inventory history into a readable format for the forecaster"""
    df = pd.DataFrame(INVENTORY_HISTORY)
    
    context = "Historical Inventory Data (Last 12 Weeks):\n\n"
    
    for product_id in df['product_id'].unique():
        product_data = df[df['product_id'] == product_id]
        context += f"\n{product_id}:\n"
        context += f"  Average Weekly Sales: {product_data['units_sold'].mean():.0f} units\n"
        context += f"  Sales Trend: {product_data['units_sold'].iloc[-3:].mean():.0f} (recent 3 weeks)\n"
        context += f"  Current Stock: {product_data['stock_level'].iloc[-1]} units\n"
        context += f"  Min Stock Level: {product_data['stock_level'].min()} units\n"
        context += f"  Max Stock Level: {product_data['stock_level'].max()} units\n"
    
    return context


def create_forecasting_task(agent) -> Task:
    """
    Task for the Inventory Forecaster to predict demand and recommend restock levels.
    """
    forecast_context = prepare_forecast_context()
    
    return Task(
        description=f"""Analyze the historical inventory data and produce a 4-week demand forecast.
        
        {forecast_context}
        
        Your analysis should include:
        1. Predicted weekly demand for each SKU over the next 4 weeks
        2. Recommended restock quantities to avoid stockouts
        3. Any patterns or trends you observe (seasonality, growth, volatility)
        4. Risk level for each product (low/medium/high) based on stock levels vs demand
        
        Provide specific numbers and justify your recommendations.""",
        agent=agent,
        expected_output="A detailed forecast report with demand predictions, restock recommendations, and risk assessment for each product SKU."
    )


def create_risk_analysis_task(agent) -> Task:
    """
    Task for the Risk Analyst to identify supply chain disruptions using RAG.
    This task receives the forecaster's output as context.
    """
    warehouse_context = "\nCurrent Warehouse Status:\n"
    for wh_id, info in WAREHOUSE_DATA.items():
        warehouse_context += f"  {wh_id} ({info['location']}): {info['current_stock']}/{info['capacity']} capacity\n"
    
    return Task(
        description=f"""Review the demand forecast from the Inventory Forecaster and search for supply chain
        disruptions that could impact our ability to meet that demand.
        
        {warehouse_context}
        
        Use the query_shipping_logs tool to investigate:
        1. Shipping delays or carrier issues that affect inbound inventory
        2. Port congestion or customs problems
        3. Weather events or other disruptions on key routes
        4. Supplier capacity issues
        5. Transportation bottlenecks (trucking, rail, etc.)
        
        For each risk you identify:
        - Describe the disruption and its potential impact
        - Estimate the severity (low/medium/high/critical)
        - Suggest which products or routes are most affected
        
        Focus on actionable intelligence that the Logistics Coordinator can use.""",
        agent=agent,
        expected_output="A risk assessment report identifying specific supply chain disruptions, their severity, and potential impact on inventory fulfillment.",
        context=[]  # Will be populated with forecasting task output at runtime
    )


def create_coordination_task(agent) -> Task:
    """
    Task for the Logistics Coordinator to synthesize insights and create an action plan.
    This task receives outputs from both the forecaster and risk analyst.
    """
    return Task(
        description="""Based on the demand forecast and risk assessment, create a comprehensive logistics plan.
        
        Your plan should include:
        1. Immediate Actions (0-7 days):
           - Urgent restocks needed
           - Route changes to avoid disruptions
           - Warehouse transfers if needed
        
        2. Short-term Strategy (1-4 weeks):
           - Purchase orders with quantities and timing
           - Carrier selection based on reliability and risk
           - Backup plans for high-risk scenarios
        
        3. Resource Allocation:
           - Which warehouses should receive inventory
           - How to balance cost vs speed given current disruptions
           - Mitigation steps for identified risks
        
        Be specific with numbers, dates, and actions. This plan needs to be executable.""",
        agent=agent,
        expected_output="An actionable logistics plan with specific recommendations for inventory movement, purchasing, routing, and risk mitigation.",
        context=[]  # Will be populated with both prior task outputs
    )
