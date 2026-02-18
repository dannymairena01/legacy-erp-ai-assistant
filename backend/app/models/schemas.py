"""Pydantic models for request/response validation."""

from datetime import datetime, date
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    """Natural language query request."""
    question: str = Field(
        ...,
        description="Natural language question about the ERP data",
        min_length=3,
        max_length=500
    )


class QueryResult(BaseModel):
    """Query execution result."""
    sql: Optional[str] = Field(None, description="Generated SQL query")
    results: List[Dict[str, Any]] = Field(default_factory=list, description="Query results")
    row_count: int = Field(0, description="Number of rows returned")
    visualization: Optional[Dict[str, Any]] = Field(None, description="Chart configuration")
    insights: Optional[str] = Field(None, description="AI-generated insights")
    error: Optional[str] = Field(None, description="Error message if query failed")


class HealthCheckResponse(BaseModel):
    """Health check response."""
    status: str = Field(..., description="Overall health status")
    environment: str = Field(..., description="Current environment")
    services: Dict[str, str] = Field(..., description="Status of individual services")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class TableSchema(BaseModel):
    """Database table schema."""
    table_name: str
    columns: List[Dict[str, Any]]
    row_count: Optional[int] = None


class SchemaResponse(BaseModel):
    """Database schema response."""
    tables: List[TableSchema]


# Customer Models
class Customer(BaseModel):
    """Customer record."""
    id: int
    name: str
    email: str
    industry: str
    created_at: datetime
    total_lifetime_value: float


# Product Models
class Product(BaseModel):
    """Product record."""
    id: int
    name: str
    category: str
    price: float
    cost: float
    stock_quantity: int


# Order Models
class OrderStatus(str):
    """Order status enum."""
    PENDING = "pending"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class Order(BaseModel):
    """Order record."""
    id: int
    customer_id: int
    order_date: date
    status: str
    total_amount: float
    region: str


class OrderItem(BaseModel):
    """Order item record."""
    id: int
    order_id: int
    product_id: int
    quantity: int
    unit_price: float


# Invoice Models
class InvoiceStatus(str):
    """Invoice status enum."""
    PENDING = "pending"
    PAID = "paid"
    OVERDUE = "overdue"
    CANCELLED = "cancelled"


class Invoice(BaseModel):
    """Invoice record."""
    id: int
    order_id: int
    invoice_date: date
    due_date: date
    paid_date: Optional[date]
    amount: float
    status: str
