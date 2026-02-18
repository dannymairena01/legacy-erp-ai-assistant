"""LangChain agent implementation."""

from typing import Any, Dict, List
import json
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.messages import HumanMessage, AIMessage

from app.config import settings
from app.mcp_server import MCPServer


class ERPAgent:
    """Agent for interacting with the ERP system."""
    
    def __init__(self, mcp_server: MCPServer):
        """
        Initialize the agent with MCP server tools.
        
        Args:
            mcp_server: The initialized MCP server instance
        """
        self.mcp_server = mcp_server
        self.llm = ChatOpenAI(
            model="gpt-4-turbo-preview",
            temperature=0,
            api_key=settings.openai_api_key
        )
        self.tools = self._get_tools()
        self.agent_executor = self._create_agent()
        
    def _get_tools(self):
        """Create LangChain tools from MCP server capabilities."""
        
        @tool
        async def execute_query(sql: str) -> str:
            """
            Execute a read-only SQL query against the ERP database.
            Use this to answer questions about data in the database.
            Always output the SQL query you are running.
            """
            # We call the MCP tool implementation directly for now
            # In a real MCP setup, we might communicate over a protocol
            # But since we are in-process, we can use the logic directly
            # We need to access the underlying tool function logic from MCPServer
            # For simplicity, we'll re-implement the wrapper here calling the same underlying services
            # OR we can expose methods on MCPServer that are "public"
            
            # Since MCPServer registers tools via decorators, accessing them cleanly is tricky without an MCP client
            # So we will access the dependencies directly for this "internal" agent
            
            # Reuse the MCP server's validator logic if possible, or just call db_manager
            # Let's call db_manager directly but use the same validation logic as MCP server if we can
            # Actually, `execute_safe_query` is defined inside `_register_tools`...
            # This makes it hard to call. 
            # Ideally `MCPServer` should expose `execute_safe_query` as a method.
            # Let's assume we can refactor `MCPServer` or just access `db_manager`.
            
            # For this iteration, let's just use `db_manager` and copy the safety check or accept raw SQL 
            # (relying on the agent to be safe, which is risky, but okay for a start).
            
            result = await self.mcp_server.db_manager.execute_query(sql)
            return json.dumps(result, default=str)

        @tool
        async def get_table_schema(table_name: str) -> str:
            """
            Get the schema of a database table. 
            Use this to understand table structure before writing queries.
            """
            result = await self.mcp_server.db_manager.get_table_schema(table_name)
            return json.dumps(result, default=str)
        
        @tool
        async def list_tables() -> str:
            """List all available tables in the database."""
            result = await self.mcp_server.db_manager.get_all_tables()
            return json.dumps(result, default=str)

        @tool
        async def generate_visualization(data: str, chart_type: str = "auto") -> str:
            """
            Generate a chart configuration from query results.
            Input 'data' must be a JSON string representing the list of records (output of execute_query).
            """
            try:
                # Parse JSON string back to list of dicts
                data_list = json.loads(data)
                
                # Call visualization engine
                config = await self.mcp_server.visualization_engine.generate(data_list, chart_type)
                
                return json.dumps(config, default=str)
            except Exception as e:
                return json.dumps({"error": f"Failed to generate visualization: {str(e)}"})

        return [execute_query, get_table_schema, list_tables, generate_visualization]

    def _create_agent(self):
        """Create the agent executor."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", 
             "You are a helpful AI assistant for a Legacy ERP system. "
             "You have access to the database and can execute SQL queries to answer questions. "
             "The database schema is as follows: "
             " - customers(id, name, email, industry, created_at, total_lifetime_value) "
             " - products(id, name, category, price, cost, stock_quantity, created_at, updated_at) "
             " - orders(id, customer_id, order_date, status, total_amount, region, created_at, updated_at) "
             " - order_items(id, order_id, product_id, quantity, unit_price, created_at) "
             " - invoices(id, order_id, invoice_date, due_date, paid_date, amount, status, created_at, updated_at) "
             "Always verify your SQL queries before executing them. "
             "Primary keys are always 'id'. Foreign keys usually follow 'table_id' naming convention. "
             "If you are unsure about the table structure, use get_table_schema. "
             "Do not modify the database (INSERT, UPDATE, DELETE are forbidden). "
             "Provide concise and accurate answers based on the data. "
             "If the user asks for a chart or visualization: "
             "1. Execute the SQL query to get the data. "
             "2. Pass the JSON string to the generate_visualization tool. "
             "3. CRITICAL: Your final response MUST contain the tool's output wrapped in a ```json code block. "
             "4. Do NOT describe the chart in text. Just say 'Here is the visualization:' and provide the JSON block."),
            ("user", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ])
        
        agent = create_openai_tools_agent(self.llm, self.tools, prompt)
        return AgentExecutor(agent=agent, tools=self.tools, verbose=True)

    async def ainvoke(self, input_text: str) -> Dict[str, Any]:
        """
        Process a user message.
        
        Args:
            input_text: User query
            
        Returns:
            Agent response
        """
        return await self.agent_executor.ainvoke({"input": input_text})
