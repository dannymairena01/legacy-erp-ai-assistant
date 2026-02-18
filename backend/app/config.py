"""Application configuration using Pydantic Settings."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    """Application settings with validation."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    # Database
    database_url: str = Field(
        default="postgresql://postgres:postgres@localhost:5432/erp_db",
        description="PostgreSQL connection string"
    )
    db_host: str = Field(default="localhost")
    db_port: int = Field(default=5432)
    db_name: str = Field(default="erp_db")
    db_user: str = Field(default="postgres")
    db_password: str = Field(default="postgres")
    
    # OpenAI
    openai_api_key: str = Field(
        default="",
        description="OpenAI API key for GPT models"
    )
    
    # Pinecone
    pinecone_api_key: str = Field(
        default="",
        description="Pinecone API key for vector store"
    )
    pinecone_environment: str = Field(default="gcp-starter")
    pinecone_index_name: str = Field(default="erp-semantic-search")
    
    # LangSmith (Optional)
    langchain_tracing_v2: bool = Field(default=False)
    langchain_endpoint: str = Field(default="https://api.smith.langchain.com")
    langchain_api_key: str = Field(default="")
    langchain_project: str = Field(default="legacy-erp-ai-assistant")
    
    # Application
    environment: str = Field(default="development")
    log_level: str = Field(default="INFO")
    allowed_origins: str = Field(
        default="http://localhost:3000,http://localhost:3001",
        description="Comma-separated list of allowed CORS origins"
    )
    
    # Security
    api_rate_limit: int = Field(default=100, description="API requests per minute")
    
    @property
    def allowed_origins_list(self) -> List[str]:
        """Parse allowed origins into a list."""
        return [origin.strip() for origin in self.allowed_origins.split(",")]
    
    @property
    def is_production(self) -> bool:
        """Check if running in production."""
        return self.environment.lower() == "production"


# Global settings instance
settings = Settings()
