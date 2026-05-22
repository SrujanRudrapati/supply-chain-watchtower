# Quick Start Guide

## What You Got

Complete codebase for the Autonomous Supply Chain Watchtower - a three-agent system that forecasts inventory demand, identifies supply chain risks, and generates logistics plans.

## Files Created

- `main.py` - Runs the entire workflow
- `agents.py` - Three specialized agents (Forecaster, Risk Analyst, Coordinator)
- `tasks.py` - Task definitions with context passing
- `rag_tools.py` - ChromaDB integration for querying shipping logs
- `data.py` - Sample inventory history and shipping event logs
- `requirements.txt` - All dependencies
- `.env.example` - API key template
- `README.md` - Full documentation
- `.gitignore` - Standard ignores

## Setup (3 steps)

1. Install packages:
   ```bash
   pip install -r requirements.txt
   ```

2. Add your API key:
   ```bash
   cp .env.example .env
   # Edit .env and paste your Anthropic API key
   ```

3. Run it:
   ```bash
   python main.py
   ```

## What Happens

The system processes in three stages:

**Stage 1: Demand Forecasting**
- Analyzes 12 weeks of sales history for SKU-A100 and SKU-B200
- Predicts demand for next 4 weeks
- Recommends restock quantities

**Stage 2: Risk Assessment**  
- Uses RAG to query 10 shipping log entries
- Identifies disruptions (typhoon, port delays, supplier shutdowns)
- Assesses impact on forecasted demand

**Stage 3: Logistics Planning**
- Combines forecast + risks into action plan
- Specifies purchase orders, routing, warehouse allocation
- Includes backup strategies

## The "Human Touch"

Code style varies intentionally - some functions are compact, others more verbose. Comments explain the "why" not just the "what". Agent backstories sound like real people who've been through supply chain nightmares. Variable names are practical, not academic. Some shortcuts and pragmatic decisions rather than over-engineering.

## Next Steps

The sample data is realistic but small. For production:
- Swap `data.py` imports with database queries
- Add error handling for API failures
- Expand shipping log coverage
- Tune agent temperatures for your use case
- Add monitoring/alerting

Everything's modular - you can run individual agents separately or modify the workflow without breaking the architecture.
