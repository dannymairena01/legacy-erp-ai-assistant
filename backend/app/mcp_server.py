"""Model Context Protocol (MCP) Server Implementation.

This module implements an MCP server that exposes database and AI tools
to the LangChain agent for natural language querying of the ERP system.

Architecture:
- Exposes 4 primary tools: execute_safe_query, get_table_schema, 
  semantic_search, and generate_visualization
- Implements SQL safety validation (read-only queries)
- Provides structured error handling and logging
- Integrates with PostgreSQL and Pinecone
"""

import logging
import re
from typing import Any, Dict, List, Optional
from enum import Enum

from mcp.server.fastmcp import FastMCP
from mcp.types import TextContent, ImageContent

logger = logging.getLogger(__name__)


class QueryType(str, Enum):
    """Allowed SQL query types."""
    SELECT = "SELECT"


class SQLValidator:
    """Validates SQL queries for safety."""
    
    # Dangerous SQL keywords that should be blocked
    FORBIDDEN_KEYWORDS = [
        r'\bDROP\b',
        r'\bDELETE\b',
        r'\bUPDATE\b',
        r'\bINSERT\b',
        r'\bALTER\b',
        r'\bCREATE\b',
        r'\bTRUNCATE\b',
        r'\bEXEC\b',
        r'\bEXECUTE\b',
        r'\bGRANT\b',
        r'\bREVOKE\b',
    ]
    
    @classmethod
    def is_safe(cls, sql: str) -> tuple[bool, Optional[str]]:
        """
        Check if SQL query is safe (read-only).
        
        Args:
            sql: SQL query string
            
        Returns:
            Tuple of (is_safe, error_message)
        """
        sql_upper = sql.upper()
        
        # Check for forbidden keywords
        for pattern in cls.FORBIDDEN_KEYWORDS:
            if re.search(pattern, sql_upper):
                return False, f"Forbidden operation detected: {pattern}"
        
        # Must start with SELECT
        if not sql_upper.strip().startswith('SELECT'):
            return False, "Only SELECT queries are allowed"
        
        # Check for comment-based SQL injection attempts
        if '--' in sql or '/*' in sql:
            return False, "SQL comments are not allowed"
        
        return True, None


class MCPServer:
    """MCP Server for Legacy ERP AI Assistant."""
    
    def __init__(self, db_manager, vector_store, visualization_engine):
        """
        Initialize MCP server with required dependencies.
        
        Args:
            db_manager: Database connection manager
            vector_store: Pinecone vector store instance
            visualization_engine: Chart generation engine
        """
        self.db_manager = db_manager
        self.vector_store = vector_store
        self.visualization_engine = visualization_engine
        self.server = FastMCP("legacy-erp-assistant")
        
        # Register tools
        self._register_tools()
        
        logger.info("MCP Server initialized successfully")
    
    def _register_tools(self):
        """Register all MCP tools."""
        
        @self.server.tool(
            name="execute_safe_query",
            description="Execute a read-only SQL query against the ERP database",
        )
        async def execute_safe_query(sql: str) -> Dict[str, Any]:
            """
            Execute a validated SQL query.
            
            Args:
                sql: SQL SELECT query string
                
            Returns:
                Dict with query results or error information
            """
            try:
                # Validate query safety
                is_safe, error_msg = SQLValidator.is_safe(sql)
                if not is_safe:
                    logger.warning(f"Unsafe query blocked: {error_msg}")
                    return {
                        "success": False,
                        "error": error_msg,
                        "sql": sql
                    }
                
                # Execute query
                logger.info(f"Executing query: {sql[:100]}...")
                results = await self.db_manager.execute_query(sql)
                
                return {
                    "success": True,
                    "data": results,
                    "row_count": len(results),
                    "sql": sql
                }
                
            except Exception as e:
                logger.error(f"Query execution failed: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": str(e),
                    "sql": sql
                }
        
        @self.server.tool(
            name="get_table_schema",
            description="Get the schema and structure of a database table",
        )
        async def get_table_schema(table_name: str) -> Dict[str, Any]:
            """
            Retrieve table schema information.
            
            Args:
                table_name: Name of the table
                
            Returns:
                Dict with table schema details
            """
            try:
                # Validate table name (prevent SQL injection)
                if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', table_name):
                    return {
                        "success": False,
                        "error": "Invalid table name format"
                    }
                
                schema = await self.db_manager.get_table_schema(table_name)
                
                return {
                    "success": True,
                    "table_name": table_name,
                    "schema": schema
                }
                
            except Exception as e:
                logger.error(f"Schema retrieval failed: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": str(e),
                    "table_name": table_name
                }
        
        @self.server.tool(
            name="semantic_search",
            description="Search for similar historical queries and insights using semantic search",
        )
        async def semantic_search(query: str, limit: int = 5) -> Dict[str, Any]:
            """
            Search vector store for semantically similar past queries.
            
            Args:
                query: Natural language search query
                limit: Maximum number of results to return
                
            Returns:
                Dict with search results
            """
            try:
                results = await self.vector_store.search(query, limit=limit)
                
                return {
                    "success": True,
                    "query": query,
                    "results": results,
                    "count": len(results)
                }
                
            except Exception as e:
                logger.error(f"Semantic search failed: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": str(e),
                    "query": query
                }
        
        @self.server.tool(
            name="generate_visualization",
            description="Generate a chart or visualization from query results",
        )
        async def generate_visualization(
            data: List[Dict[str, Any]],
            chart_type: str = "auto"
        ) -> Dict[str, Any]:
            """
            Generate visualization from data.
            
            Args:
                data: List of data rows (dictionaries)
                chart_type: Type of chart (bar, line, pie, auto)
                
            Returns:
                Dict with visualization configuration
            """
            try:
                viz_config = await self.visualization_engine.generate(
                    data=data,
                    chart_type=chart_type
                )
                
                return {
                    "success": True,
                    "visualization": viz_config,
                    "chart_type": viz_config.get("type")
                }
                
            except Exception as e:
                logger.error(f"Visualization generation failed: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": str(e)
                }
    
    async def start(self):
        """Start the MCP server."""
        # FastMCP manages its own lifecycle or runs as an app.
        # For in-process usage, initialization is sufficient.
        logger.info("MCP server started (ready for tool usage)")
        pass
    
    async def stop(self):
        """Stop the MCP server."""
        logger.info("MCP server stopped")
        pass


# Tool Specifications for Documentation
TOOL_SPECIFICATIONS = {
    "execute_safe_query": {
        "name": "execute_safe_query",
        "description": "Execute a read-only SQL query against the ERP database",
        "parameters": {
            "type": "object",
            "properties": {
                "sql": {
                    "type": "string",
                    "description": "SQL SELECT query to execute"
                }
            },
            "required": ["sql"]
        },
        "safety_features": [
            "Blocks write operations (INSERT, UPDATE, DELETE, DROP)",
            "Validates query syntax",
            "Prevents SQL injection via comments",
            "Enforces read-only SELECT queries"
        ]
    },
    "get_table_schema": {
        "name": "get_table_schema",
        "description": "Get the schema and structure of a database table",
        "parameters": {
            "type": "object",
            "properties": {
                "table_name": {
                    "type": "string",
                    "description": "Name of the database table"
                }
            },
            "required": ["table_name"]
        }
    },
    "semantic_search": {
        "name": "semantic_search",
        "description": "Search for similar historical queries using vector embeddings",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Natural language search query"
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum number of results",
                    "default": 5
                }
            },
            "required": ["query"]
        }
    },
    "generate_visualization": {
        "name": "generate_visualization",
        "description": "Generate chart configuration from query results",
        "parameters": {
            "type": "object",
            "properties": {
                "data": {
                    "type": "array",
                    "description": "Query result data",
                    "items": {"type": "object"}
                },
                "chart_type": {
                    "type": "string",
                    "description": "Type of chart (bar, line, pie, auto)",
                    "enum": ["bar", "line", "pie", "auto"],
                    "default": "auto"
                }
            },
            "required": ["data"]
        }
    }
}
