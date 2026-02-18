"""FastAPI application entry point."""

import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator, Dict, Any

from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.config import settings
from app.models.db_manager import DatabaseManager
from app.agents.vector_store import PineconeVectorStore
from app.agents.visualization import VisualizationEngine
from app.mcp_server import MCPServer
from app.agents.agent import ERPAgent

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    """Application lifespan manager."""
    logger.info("Starting Legacy ERP AI Assistant...")
    logger.info(f"Environment: {settings.environment}")
    
    # Initialize Core Services
    logger.info("Initializing services...")
    
    # 1. Database Manager
    app.state.db_manager = DatabaseManager()
    
    # 2. Vector Store
    app.state.vector_store = PineconeVectorStore()
    
    # 3. Visualization Engine
    app.state.viz_engine = VisualizationEngine()
    
    # 4. MCP Server
    app.state.mcp_server = MCPServer(
        db_manager=app.state.db_manager,
        vector_store=app.state.vector_store,
        visualization_engine=app.state.viz_engine
    )
    
    await app.state.mcp_server.start()
    
    # 5. ERP Agent
    # Initialize implementation of agent
    app.state.erp_agent = ERPAgent(app.state.mcp_server)
    
    logger.info("All services initialized successfully.")
    
    yield
    
    logger.info("Shutting down gracefully...")
    # TODO: Close database connections
    await app.state.mcp_server.stop()


# Create FastAPI app
app = FastAPI(
    title="Legacy ERP AI Assistant",
    description="Production-grade AI assistant for legacy ERP systems",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Legacy ERP AI Assistant API",
        "version": "1.0.0",
        "status": "operational"
    }


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "environment": settings.environment,
        "services": {
            "database": "connected" if hasattr(app.state, "db_manager") else "pending",
            "pinecone": "connected" if hasattr(app.state, "vector_store") else "pending",
            "mcp_server": "active" if hasattr(app.state, "mcp_server") else "pending",
            "agent": "ready" if hasattr(app.state, "erp_agent") else "pending"
        }
    }


class ChatRequest(BaseModel):
    message: str


@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    """
    Chat endpoint for interaction with the ERP Agent.
    """
    if not hasattr(app.state, "erp_agent"):
        raise HTTPException(status_code=503, detail="Agent service not initialized")
        
    try:
        response = await app.state.erp_agent.ainvoke(request.message)
        return {
            "response": response["output"],
            "metadata": {
                # Add any metadata about tool usage here if needed
            }
        }
    except Exception as e:
        logger.error(f"Error processing chat request: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler for production-friendly error responses."""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc) if settings.environment == "development" else "An error occurred"
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.environment == "development"
    )
