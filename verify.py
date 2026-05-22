"""
Quick verification tests for the Supply Chain Watchtower.
Run this to check if everything is set up correctly.
"""

import os
import sys

def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    try:
        import crewai
        import langchain
        import langchain_anthropic
        import chromadb
        import pandas
        import sklearn
        from dotenv import load_dotenv
        print("✓ All packages imported successfully\n")
        return True
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        print("Run: pip install -r requirements.txt\n")
        return False

def test_api_key():
    """Check if API key is configured"""
    print("Testing API key...")
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("✗ ANTHROPIC_API_KEY not found in .env file")
        print("Copy .env.example to .env and add your API key\n")
        return False
    elif api_key == "your_api_key_here":
        print("✗ API key not updated in .env file")
        print("Replace 'your_api_key_here' with your actual API key\n")
        return False
    else:
        print(f"✓ API key found (starts with: {api_key[:15]}...)\n")
        return True

def test_rag_system():
    """Test if ChromaDB and RAG tools work"""
    print("Testing RAG system...")
    try:
        from rag_tools import rag_system
        rag_system.initialize()
        
        # Try a sample query
        results = rag_system.query_logs("shipping delays", n_results=2)
        if results:
            print(f"✓ RAG system working - found {len(results)} results")
            print(f"  Sample: {results[0]['content'][:80]}...\n")
            return True
        else:
            print("✗ RAG query returned no results\n")
            return False
    except Exception as e:
        print(f"✗ RAG system error: {e}\n")
        return False

def test_data():
    """Verify sample data is loaded"""
    print("Testing sample data...")
    try:
        from data import INVENTORY_HISTORY, SHIPPING_LOGS, WAREHOUSE_DATA
        print(f"✓ Inventory records: {len(INVENTORY_HISTORY)}")
        print(f"✓ Shipping logs: {len(SHIPPING_LOGS)}")
        print(f"✓ Warehouses: {len(WAREHOUSE_DATA)}\n")
        return True
    except Exception as e:
        print(f"✗ Data loading error: {e}\n")
        return False

def test_agents():
    """Test if agents can be created"""
    print("Testing agent creation...")
    try:
        from agents import create_inventory_forecaster, create_risk_analyst, create_logistics_coordinator
        from rag_tools import query_shipping_logs
        
        forecaster = create_inventory_forecaster()
        risk_analyst = create_risk_analyst(tools=[query_shipping_logs])
        coordinator = create_logistics_coordinator()
        
        print(f"✓ Forecaster: {forecaster.role}")
        print(f"✓ Risk Analyst: {risk_analyst.role}")
        print(f"✓ Coordinator: {coordinator.role}\n")
        return True
    except Exception as e:
        print(f"✗ Agent creation error: {e}\n")
        return False

def test_llm_connection():
    """Test if we can connect to Claude"""
    print("Testing Claude API connection...")
    try:
        from langchain_anthropic import ChatAnthropic
        from dotenv import load_dotenv
        load_dotenv()
        
        llm = ChatAnthropic(
            model="claude-sonnet-4-5-20241022",
            anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
            temperature=0.3
        )
        
        # Try a simple call
        response = llm.invoke("Reply with just the word 'working'")
        print(f"✓ Claude responded: {response.content}\n")
        return True
    except Exception as e:
        print(f"✗ Claude API error: {e}")
        print("Check your API key and internet connection\n")
        return False

def main():
    print("\n" + "="*60)
    print("SUPPLY CHAIN WATCHTOWER - SYSTEM VERIFICATION")
    print("="*60 + "\n")
    
    tests = [
        ("Package Installation", test_imports),
        ("API Key Configuration", test_api_key),
        ("Sample Data", test_data),
        ("RAG System", test_rag_system),
        ("Agent Creation", test_agents),
        ("Claude API Connection", test_llm_connection),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            results.append(test_func())
        except Exception as e:
            print(f"✗ {name} failed with unexpected error: {e}\n")
            results.append(False)
    
    print("="*60)
    print(f"RESULTS: {sum(results)}/{len(results)} tests passed")
    print("="*60 + "\n")
    
    if all(results):
        print("🎉 All systems operational! Ready to run:")
        print("   python main.py\n")
    else:
        print("⚠️  Some tests failed. Fix the issues above before running main.py\n")
    
    return all(results)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
