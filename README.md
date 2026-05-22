# Autonomous Supply Chain Watchtower

Multi-agent system for supply chain forecasting, risk analysis, and logistics coordination. Uses CrewAI to orchestrate three specialized agents that analyze inventory data, identify disruptions, and generate actionable plans.

## Setup

**Requirements:**
- Python 3.11+
- Anthropic API key

**Install:**
```bash
pip install -r requirements.txt
cp .env.example .env
# add your API key to .env
```

**Run:**
```bash
python main.py
```

## How it works

Three agents run sequentially:

1. **Inventory Forecaster** - analyzes 12 weeks of sales history, predicts demand
2. **Risk Analyst** - queries shipping logs via RAG, finds disruptions  
3. **Logistics Coordinator** - combines both outputs into a logistics plan

Each agent's output becomes context for the next one through CrewAI's task system.

## Project structure

```
├── main.py              # Entry point
├── agents.py            # Agent definitions
├── tasks.py             # Task specs
├── rag_tools.py         # ChromaDB + RAG
├── data.py              # Sample data
└── requirements.txt
```

## RAG implementation

Shipping logs get embedded in ChromaDB. The Risk Analyst has a `query_shipping_logs` tool for semantic search over disruption events.

## Notes

- Sample data is in `data.py` - swap with real DB connections for production
- Model is claude-sonnet-4-5, change in `agents.py` if needed
- Runs take ~2-5 minutes depending on agent verbosity

