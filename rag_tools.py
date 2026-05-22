"""
RAG tools for querying shipping logs and supply chain events.
Uses ChromaDB for local vector storage and retrieval.
"""

import chromadb
from chromadb.config import Settings
from langchain.tools import tool
from typing import List, Dict
import json
from data import SHIPPING_LOGS


class SupplyChainRAG:
    def __init__(self, persist_directory: str = "./chroma_db"):
        self.persist_directory = persist_directory
        self.client = None
        self.collection = None
        
    def initialize(self):
        """Set up ChromaDB and load shipping logs"""
        self.client = chromadb.Client(Settings(
            persist_directory=self.persist_directory,
            anonymized_telemetry=False
        ))
        
        # Create or get collection
        try:
            self.collection = self.client.get_collection("shipping_logs")
            print(f"Loaded existing collection with {self.collection.count()} documents")
        except:
            self.collection = self.client.create_collection(
                name="shipping_logs",
                metadata={"description": "Supply chain events and shipping logs"}
            )
            self._load_shipping_data()
            print(f"Created new collection with {self.collection.count()} documents")
    
    def _load_shipping_data(self):
        """Embed and store shipping logs in ChromaDB"""
        documents = []
        metadatas = []
        ids = []
        
        for idx, log in enumerate(SHIPPING_LOGS):
            # Combine fields into searchable text
            doc_text = f"[{log['timestamp']}] {log['event']}"
            if log['route'] != "N/A":
                doc_text += f" Route: {log['route']}"
            if log['carrier'] != "N/A":
                doc_text += f" Carrier: {log['carrier']}"
            
            documents.append(doc_text)
            metadatas.append({
                "timestamp": log['timestamp'],
                "route": log['route'],
                "carrier": log['carrier']
            })
            ids.append(f"log_{idx}")
        
        # batch add is faster than one-by-one
        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
    
    def query_logs(self, query: str, n_results: int = 5) -> List[Dict]:
        """Query shipping logs based on semantic similarity"""
        if not self.collection:
            self.initialize()
        
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        # Format results for agent consumption
        formatted = []
        if results['documents'] and len(results['documents']) > 0:
            for i, doc in enumerate(results['documents'][0]):
                formatted.append({
                    "content": doc,
                    "metadata": results['metadatas'][0][i] if results['metadatas'] else {}
                })
        
        return formatted


# Global RAG instance
rag_system = SupplyChainRAG()


@tool("query_shipping_logs")
def query_shipping_logs(query: str) -> str:
    """
    Search through shipping logs and supply chain events.
    Useful for finding delays, disruptions, carrier issues, or route problems.
    
    Args:
        query: Natural language query about shipping or supply chain events
        
    Returns:
        Relevant shipping log entries as formatted text
    """
    results = rag_system.query_logs(query, n_results=5)
    
    if not results:
        return "No relevant shipping logs found."
    
    # Format results in a readable way
    output = "Relevant Supply Chain Events:\n\n"
    for i, result in enumerate(results, 1):
        output += f"{i}. {result['content']}\n"
        if result['metadata'].get('route') != "N/A":
            output += f"   Route: {result['metadata']['route']}\n"
        output += "\n"
    
    return output
