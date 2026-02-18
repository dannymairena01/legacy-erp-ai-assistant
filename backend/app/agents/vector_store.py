"""Vector store implementation for semantic search using Pinecone."""

import logging
import asyncio
from typing import List, Dict, Any, Optional
import time

from pinecone import Pinecone, ServerlessSpec
from langchain_openai import OpenAIEmbeddings
from app.config import settings

logger = logging.getLogger(__name__)

class PineconeVectorStore:
    """Manages vector embeddings and semantic search."""
    
    def __init__(self):
        """Initialize vector store."""
        self.api_key = settings.pinecone_api_key
        self.environment = settings.pinecone_environment
        self.index_name = settings.pinecone_index_name
        self.openai_api_key = settings.openai_api_key
        
        if not self.api_key or not self.openai_api_key:
            logger.warning("Pinecone or OpenAI API key not found. Vector store will be disabled.")
            self.pc = None
            self.index = None
            self.embeddings = None
            return

        try:
            # Initialize Pinecone
            self.pc = Pinecone(api_key=self.api_key)
            
            # Check if index exists, create if not
            existing_indexes = [index.name for index in self.pc.list_indexes()]
            if self.index_name not in existing_indexes:
                logger.info(f"Creating new Pinecone index: {self.index_name}")
                self.pc.create_index(
                    name=self.index_name,
                    dimension=1536, # OpenAI text-embedding-3-small dimension
                    metric='cosine',
                    spec=ServerlessSpec(
                        cloud='aws',
                        region='us-east-1'
                    )
                )
                # Wait for index to be ready
                while not self.pc.describe_index(self.index_name).status['ready']:
                    time.sleep(1)
            
            self.index = self.pc.Index(self.index_name)
            
            # Initialize Embeddings
            self.embeddings = OpenAIEmbeddings(
                model="text-embedding-3-small",
                openai_api_key=self.openai_api_key
            )
            
            logger.info(f"Initialized Vector Store with index: {self.index_name}")
            
            # Seed initial data if empty
            asyncio.create_task(self._seed_initial_data())
            
        except Exception as e:
            logger.error(f"Failed to initialize Pinecone: {e}")
            self.pc = None
            self.index = None

    async def _seed_initial_data(self):
        """Seed the index with some initial historical queries if empty."""
        try:
            stats = self.index.describe_index_stats()
            if stats.total_vector_count == 0:
                logger.info("Seeding initial historical data...")
                initial_queries = [
                    {
                        "text": "Show me top customers by revenue",
                        "sql": "SELECT c.name, c.total_lifetime_value FROM customers c ORDER BY total_lifetime_value DESC LIMIT 10",
                        "description": "Finds high-value customers based on lifetime value."
                    },
                    {
                        "text": "Which products are low on stock?",
                        "sql": "SELECT name, stock_quantity FROM products WHERE stock_quantity < 20 ORDER BY stock_quantity ASC",
                        "description": "Identifies products with low inventory levels."
                    },
                    {
                        "text": "Monthly sales trends for 2023",
                        "sql": "SELECT DATE_TRUNC('month', order_date) as month, SUM(total_amount) as revenue FROM orders WHERE order_date BETWEEN '2023-01-01' AND '2023-12-31' GROUP BY month ORDER BY month",
                        "description": "Analyzes monthly revenue trends for the year 2023."
                    },
                    {
                        "text": "List of overdue invoices",
                        "sql": "SELECT i.id, c.name, i.amount, i.due_date FROM invoices i JOIN orders o ON i.order_id = o.id JOIN customers c ON o.customer_id = c.id WHERE i.status = 'overdue'",
                        "description": "Retrieves details of unpaid invoices past their due date."
                    }
                ]
                
                for i, item in enumerate(initial_queries):
                    embedding = await self.embeddings.aembed_query(item["text"])
                    self.index.upsert(vectors=[
                        {
                            "id": f"seed_{i}",
                            "values": embedding,
                            "metadata": item
                        }
                    ])
                logger.info("Seeding complete.")
        except Exception as e:
            logger.error(f"Error seeding data: {e}")

    async def search(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search for semantically similar items.
        
        Args:
            query: The search query
            limit: Max results
            
        Returns:
            List of matching records
        """
        if not self.index or not self.embeddings:
            logger.warning("Vector store not initialized. Returning empty results.")
            return []
            
        try:
            # Generate embedding
            embedding = await self.embeddings.aembed_query(query)
            
            # Query Pinecone
            results = self.index.query(
                vector=embedding,
                top_k=limit,
                include_metadata=True
            )
            
            matches = []
            for match in results.matches:
                matches.append({
                    "id": match.id,
                    "score": match.score,
                    "metadata": match.metadata
                })
                
            logger.info(f"Found {len(matches)} matches for query: {query}")
            return matches
            
        except Exception as e:
            logger.error(f"Error executing vector search: {e}")
            return []
