# Legacy ERP AI Assistant 🤖

A production-grade AI-powered assistant that connects to a legacy ERP database, enabling users to query, analyze, and extract insights using natural language. Built to showcase enterprise AI engineering capabilities for job applications.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/)
[![Next.js](https://img.shields.io/badge/Next.js-14-black.svg)](https://nextjs.org/)
[![Next.js](https://img.shields.io/badge/Next.js-14-black.svg)](https://nextjs.org/)

## 💡 What It Does (The "Elevator Pitch")

Usually, answering simple business questions like *"Who are our top 10 customers?"* or *"Which products are low on stock?"* requires waiting for a data analyst to write complex SQL queries.

**This AI Assistant solves that bottleneck.**

It allows anyone in the company to ask questions in plain English. The AI understands the question, safely queries the live database, and instantly returns the answer—even generating charts automatically when helpful. It also learns from past questions to get smarter over time.

## 🎯 What Makes This Special

This isn't a simple demo—it's a **production-ready enterprise AI system** that demonstrates:

- ✅ **AI Agent Architecture** with LangChain, OpenAI GPT-4, and Model Context Protocol (MCP)
- ✅ **SQL Safety Validation** preventing destructive operations (no DROP, DELETE, UPDATE)
- ✅ **Semantic Search** over historical data using Pinecone vector embeddings
- ✅ **Auto-Visualization** that dynamically generates charts based on data structure
- ✅ **Production Database Design** with constraints, indexes, triggers, and views
- ✅ **Realistic ERP Data** with seasonal trends, regional variations, and anomalies
- ✅ **Full Observability** via LangSmith tracing and monitoring
- ✅ **Cloud-Ready Deployment** for Railway (backend) and Vercel (frontend)
- ✅ **Type-Safe** throughout (Python type hints + TypeScript)

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│                    (Next.js 14 + shadcn/ui)                     │
└────────────────┬────────────────────────────────────────────────┘
                 │
                 │ HTTP/REST
                 ▼
┌─────────────────────────────────────────────────────────────────┐
│                       FASTAPI BACKEND                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │  SQL Agent   │  │  Insights    │  │  MCP Server  │         │
│  │  (LangChain) │  │  Agent       │  │  (Tools)     │         │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘         │
│         │                  │                  │                 │
│         └──────────────────┴──────────────────┘                 │
│                            │                                     │
└────────────────────────────┼─────────────────────────────────────┘
                             │
           ┌─────────────────┼─────────────────┐
           ▼                 ▼                 ▼
  ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
  │ PostgreSQL  │   │  Pinecone   │   │   OpenAI    │
  │   (ERP DB)  │   │  (Vectors)  │   │  (GPT-4)    │
  └─────────────┘   └─────────────┘   └─────────────┘
```

## 🛠️ Tech Stack & Justification

### Backend
| Technology | Purpose | Why This Choice |
|------------|---------|----------------|
| **FastAPI** | REST API framework | Async support, auto-docs, production-proven |
| **LangChain** | AI agent orchestration | Industry standard for LLM applications |
| **OpenAI GPT-4** | Language model | Best-in-class reasoning for SQL generation |
| **MCP** | Tool protocol | Clean abstraction for AI-tool interaction |
| **PostgreSQL 16** | ERP database | Enterprise-grade, ACID compliance, advanced features |
| **Pinecone** | Vector database | Managed, fast semantic search |
| **LangSmith** | Observability | LLM-specific tracing and debugging |

### Frontend
| Technology | Purpose | Why This Choice |
|------------|---------|----------------|
| **Next.js 14** | React framework | App Router, server actions, production-optimized |
| **shadcn/ui** | Component library | Accessible, customizable, modern design |
| **Tailwind CSS** | Styling | Utility-first, consistent design system |
| **Recharts** | Data visualization | React-native, declarative charts |
| **TypeScript** | Type safety | Catch errors early, better DX |

### Infrastructure
| Technology | Purpose | Why This Choice |
|------------|---------|----------------|
| **Docker Compose** | Local development | Reproducible environment |
| **Railway** | Backend deployment | Easy Postgres hosting, auto-deploy |
| **Vercel** | Frontend deployment | Next.js optimized, CDN, free tier |

## 📦 Database Schema

**5 core tables modeling a realistic ERP system:**

```sql
customers (120 records)
├── id, name, email, industry, created_at
└── total_lifetime_value

products (60 records)
├── id, name, category, price, cost
└── stock_quantity

orders (700+ records)
├── id, customer_id, order_date, status
└── total_amount, region

order_items (1500+ records)
├── id, order_id, product_id
└── quantity, unit_price

invoices (700+ records)
├── id, order_id, invoice_date, due_date
└── paid_date, amount, status
```

**Built-in patterns for interesting queries:**
- 📈 **Seasonal Q4 spikes** (30% more orders Oct-Dec)
- 🌍 **Regional variations** (East 30%, West 25%, North 20%, South 15%, Central 10%)
- ⚠️ **Anomalies**: customer churn, inventory shortages, overdue invoices

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 20+ (for local frontend development)
- OpenAI API key
- Pinecone API key (optional for Phase 2)

### 1. Clone & Configure

```bash
git clone <your-repo-url>
cd legERPAIassistant

# Copy environment template
cp backend/.env.example backend/.env
```

### 2. Add Your API Keys

Edit `backend/.env`:
```env
OPENAI_API_KEY=your_actual_openai_key_here
PINECONE_API_KEY=your_pinecone_key_here  # Optional for Phase 2
```

### 3. Start Everything

```bash
docker-compose up
```

This will:
- Start PostgreSQL with ERP schema + seed data
- Launch FastAPI backend on `http://localhost:8000`
- Run Next.js frontend on `http://localhost:3000`

### 4. Verify Setup

```bash
# Check backend health
curl http://localhost:8000/api/health

# Check database
docker exec -it erp-database psql -U postgres -d erp_db -c "SELECT COUNT(*) FROM customers;"
```

## 📝 Example Queries to Try

Once the system is fully implemented (Phase 2+), you'll be able to ask:

### Basic Analytics
```
"Show me the top 10 customers by revenue"
"What products had the highest sales growth in Q4 2024?"
"Which region has the most overdue invoices?"
```

### Trend Analysis
```
"Compare Q4 2023 vs Q4 2024 sales performance"
"Show me monthly order trends for the Technology industry"
"Which product categories have declining sales?"
```

### Anomaly Detection
```
"Find customers who stopped ordering in the last 6 months"
"Which products have critically low inventory?"
"Show me invoices overdue by more than 60 days"
```

### Complex Queries
```
"What's the average profit margin by product category?"
"Show me customer lifetime value by industry, sorted descending"
"Which sales rep (region) is underperforming relative to Q3?"
```

## 🗂️ Project Structure

```
legacy-erp-ai-assistant/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── config.py            # Environment configuration
│   │   ├── mcp_server.py        # MCP server + SQL validator
│   │   ├── agents/
│   │   │   ├── sql_agent.py     # Natural language → SQL
│   │   │   └── insights_agent.py # Analysis & insights
│   │   ├── tools/
│   │   │   ├── database.py      # PostgreSQL connection
│   │   │   ├── vector_search.py # Pinecone integration
│   │   │   └── visualization.py # Chart generation logic
│   │   └── models/
│   │       └── schemas.py       # Pydantic validation models
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── app/
│   │   ├── page.tsx             # Main chat interface
│   │   ├── layout.tsx           # Root layout
│   │   └── globals.css          # Global styles
│   ├── components/
│   │   ├── chat-interface.tsx   # Chat UI (Phase 3)
│   │   ├── query-results.tsx    # Results table
│   │   └── chart-display.tsx    # Visualization
│   ├── package.json
│   └── next.config.js
├── database/
│   ├── schema.sql               # PostgreSQL schema
│   └── seed_data.sql            # Realistic sample data
├── docker-compose.yml
└── README.md
```

## 🔒 Security Features

- ✅ **SQL Injection Prevention**: Parameterized queries + input validation
- ✅ **Read-Only SQL**: Blocks DROP, DELETE, UPDATE, INSERT via regex validation
- ✅ **CORS Configuration**: Whitelisted origins only
- ✅ **Environment Variables**: No hardcoded secrets
- ✅ **Rate Limiting**: API endpoint protection (Phase 2)
- ✅ **Type Validation**: Pydantic models for all inputs

## 📊 Current Status (Phase 3 ✅)

### Completed
- [x] Complete project structure
- [x] PostgreSQL schema with constraints, indexes, views, triggers
- [x] Realistic seed data (120 customers, 60 products, 700+ orders)
- [x] MCP server architecture with 4 core tools
- [x] FastAPI application skeleton
- [x] Next.js frontend setup
- [x] Docker Compose for local development
- [x] **Backend Implementation** (Database integration, MCP tools, LangChain Agent)
- [x] **Frontend Implementation** (Chat interface, Markdown rendering, Visualization)

### Next Steps (Phase 4)
- [ ] End-to-end testing
- [ ] Deploy to Railway + Vercel
- [ ] Demo video

## 🧪 Development

### Run Backend Only
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Run Frontend Only
```bash
cd frontend
npm install
npm run dev
```

### Database Management
```bash
# Access PostgreSQL shell
docker exec -it erp-database psql -U postgres -d erp_db

# Run custom queries
docker exec -it erp-database psql -U postgres -d erp_db -c "SELECT * FROM customer_order_summary LIMIT 5;"

# Reset database
docker-compose down -v  # Removes volumes
docker-compose up       # Recreates with fresh data
```

## 🚢 Deployment (Phase 4)

### Backend to Railway
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

### Frontend to Vercel
```bash
# Install Vercel CLI
npm install -g vercel

cd frontend
vercel
```

### Environment Variables
Set these in Railway/Vercel dashboards:
- `OPENAI_API_KEY`
- `PINECONE_API_KEY`
- `DATABASE_URL` (Railway provides this automatically)
- `LANGCHAIN_API_KEY` (optional)

## 🎥 Demo Video

[Placeholder for demo video link]

## 🤝 Contributing

This is a portfolio project, but feedback is welcome! Open an issue if you spot bugs or have suggestions.

## 📄 License

MIT License - feel free to use this as inspiration for your own projects.

## 🙏 Acknowledgments

This project demonstrates production-ready patterns inspired by real-world enterprise AI implementations. Built to showcase:
- AI agent architecture
- Full-stack development
- Database design
- Cloud deployment
- Enterprise-grade code quality

---

**Built with ❤️ as a portfolio piece to demonstrate production AI engineering skills**

For questions or to discuss this project:  
📧 [Your email or LinkedIn]  
💼 [Portfolio link]  
🐙 [GitHub profile]
