"""Database manager for MCP server operations."""

import logging
from typing import Any, Dict, List, Optional
from sqlalchemy import text, inspect

from app.models.database import engine, AsyncSessionLocal

logger = logging.getLogger(__name__)


class DatabaseManager:
    """Manages database operations for the MCP server."""
    
    def __init__(self):
        """Initialize database manager."""
        self.engine = engine
        
    async def execute_query(self, sql: str, params: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """
        Execute a raw SQL query and return results as a list of dictionaries.
        
        Args:
            sql: The SQL query to execute
            params: Optional query parameters
            
        Returns:
            List of dictionaries representing rows
        """
        async with AsyncSessionLocal() as session:
            try:
                # Execute query
                result = await session.execute(text(sql), params or {})
                
                # Fetch all rows
                rows = result.fetchall()
                
                # Get column names
                keys = result.keys()
                
                # Convert to list of dicts
                return [dict(zip(keys, row)) for row in rows]
                
            except Exception as e:
                logger.error(f"Database query error: {e}")
                raise

    async def get_table_schema(self, table_name: str) -> List[Dict[str, Any]]:
        """
        Get the schema for a specific table.
        
        Args:
            table_name: Name of the table
            
        Returns:
            List of column definitions
        """
        # Note: SQLAlchemy inspect is synchronous, so we might need a sync engine for this 
        # or run it in a thread. For simplicity in this async context, we can query 
        # information_schema directly which is often better for LLMs anyway as we can 
        # control exactly what info we return.
        
        sql = """
        SELECT 
            column_name, 
            data_type, 
            is_nullable, 
            column_default
        FROM 
            information_schema.columns 
        WHERE 
            table_name = :table_name
            AND table_schema = 'public'
        ORDER BY 
            ordinal_position;
        """
        
        return await self.execute_query(sql, {"table_name": table_name})

    async def get_all_tables(self) -> List[str]:
        """Get list of all tables in the public schema."""
        sql = """
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        AND table_type = 'BASE TABLE';
        """
        
        results = await self.execute_query(sql)
        return [row["table_name"] for row in results]
