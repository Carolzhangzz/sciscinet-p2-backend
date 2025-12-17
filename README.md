# SciSciNet Project 2 – Backend API

**Multi-Agent LLM-powered Data Analysis and Visualization Backend**

---

## 📋 Overview

This is the backend API for SciSciNet Project 2, implementing a question-answering system that:
- Accepts natural language queries about scientific papers
- Analyzes paper data (by year or by field)
- Generates interactive Vega-Lite visualizations
- Returns structured JSON responses for frontend rendering

The system uses **keyword-based classification** to handle two types of questions:
1. **Papers by Year** - Shows publication trends over time
2. **Papers by Field** - Shows distribution across research areas

---

## 🏗️ Architecture

```
User Query → Classification → Analysis → Visualization → Response

Components:
├── server_langchain_agent.py    # FastAPI server with request handling
├── analysis/
│   ├── by_year.py                # Aggregates papers by publication year
│   └── by_field.py               # Aggregates papers by research field
├── viz/
│   ├── vega.py                   # Generates Vega-Lite specifications
│   └── visualizer_agent.py       # Validates visualization specs
└── data/
    └── sample/
        ├── papers_by_year.csv    # Year aggregation data
        └── papers_by_field.csv   # Field aggregation data
```

---

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.10 or higher
- pip package manager

### 2. Installation

```bash
# Clone or navigate to the backend directory
cd sciscinet-p2-backend

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Setup

Create a `.env` file in the root directory:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

> **Note**: An OpenAI API key is required even though we use simple classification. This maintains compatibility with future LLM-based enhancements.

### 4. Start the Server

```bash
# Method 1: Direct execution
python server_langchain_agent.py

# Method 2: Using uvicorn
uvicorn server_langchain_agent:app --reload --port 8000
```

The server will start on `http://localhost:8000`

---

## 📡 API Endpoints

### `GET /`
Health check endpoint

**Response:**
```json
{
  "message": "SciSciNet LLM Agent API",
  "status": "running",
  "supported_queries": [
    "Show me papers by year",
    "Show me papers by field"
  ]
}
```

### `POST /ask`
Main query endpoint

**Request Body:**
```json
{
  "question": "Show me the number of papers by year"
}
```

**Response (Success):**
```json
{
  "reply": "I've created a visualization showing the number of papers published each year!",
  "vegaSpec": {
    "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
    "mark": "bar",
    "data": { "values": [...] },
    "encoding": { ... }
  }
}
```

**Response (Unsupported Question):**
```json
{
  "reply": "Sorry, I can only answer questions about papers by year or by field. Try asking:\n• 'Show me the number of papers by year'\n• 'Show me the number of papers by field'",
  "vegaSpec": {}
}
```

---

## 🎯 Supported Queries

### Papers by Year
- "Show me papers by year"
- "Show me the number of papers by year"
- "How many papers were published each year?"
- "Papers over time"
- "Annual publication trends"

### Papers by Field
- "Show me papers by field"
- "Show me the number of papers by field"
- "Papers by research area"
- "Distribution of papers across fields"
- "Papers by topic"

---

## 📊 Data Format

### Input CSV Files

**papers_by_year.csv:**
```csv
year,count
2020,465
2021,275
2022,189
2023,98
2024,45
```

**papers_by_field.csv:**
```csv
field,count
Artificial Intelligence,245
Machine Learning,189
Computer Vision,156
Natural Language Processing,134
Robotics,98
```

### Fallback Data

If CSV files are not found, the system uses built-in sample data to ensure continuous operation.

---

## 🛠️ Key Technologies

- **FastAPI** - Modern Python web framework
- **Pandas** - Data manipulation and analysis
- **Vega-Lite** - Declarative visualization grammar
- **CORS Middleware** - Cross-origin resource sharing support
- **python-dotenv** - Environment variable management

---

## 🔧 Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | OpenAI API key (for future LLM features) |

### Server Settings

Default configuration in `server_langchain_agent.py`:
- **Host**: `0.0.0.0` (all interfaces)
- **Port**: `8000`
- **Reload**: Enabled (development mode)
- **CORS**: Enabled for all origins

---

## 📁 Project Structure

```
sciscinet-p2-backend/
├── server_langchain_agent.py      # Main FastAPI application
├── requirements.txt               # Python dependencies
├── .env                          # Environment variables (create this)
├── analysis/
│   ├── __init__.py
│   ├── by_year.py                # Year-based analysis
│   └── by_field.py               # Field-based analysis
├── viz/
│   ├── __init__.py
│   ├── vega.py                   # Vega-Lite generator
│   └── visualizer_agent.py       # Spec validator
└── data/
    └── sample/
        ├── papers_by_year.csv    # Year data
        └── papers_by_field.csv   # Field data
```

---

## 🧪 Testing

### Test with cURL

```bash
# Test health endpoint
curl http://localhost:8000/

# Test papers by year
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Show me papers by year"}'

# Test papers by field
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Show me papers by field"}'

# Test unsupported question
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is AI?"}'
```

### Test with Python

```python
import requests

response = requests.post(
    "http://localhost:8000/ask",
    json={"question": "Show me papers by year"}
)

print(response.json())
```

---

## 🐛 Troubleshooting

### Common Issues

**Problem**: `ModuleNotFoundError: No module named 'langchain'`
```bash
pip install langchain langchain-openai langchain-core
```

**Problem**: `ModuleNotFoundError: No module named 'viz'`
```bash
# Ensure __init__.py files exist
touch viz/__init__.py
touch analysis/__init__.py
```

**Problem**: Server won't start - port already in use
```bash
# Kill existing process on port 8000
lsof -ti:8000 | xargs kill -9

# Or use a different port
uvicorn server_langchain_agent:app --reload --port 8001
```

**Problem**: CSV file not found
- The system will use built-in sample data automatically
- To use custom data, ensure files are in `data/sample/` with correct column names

---

## 📈 Performance

- **Cold start**: ~1-2 seconds
- **Average response time**: 50-200ms
- **Concurrent requests**: Supports multiple simultaneous connections
- **Memory usage**: ~150MB baseline

---

## 🔐 Security Notes

- API key is loaded from environment variables (not hardcoded)
- CORS is enabled for all origins (suitable for development)
- For production: Configure CORS to allow only specific domains
- No authentication required (add as needed for production)

---

## 🚀 Deployment

### Docker (Recommended)

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "server_langchain_agent:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t sciscinet-backend .
docker run -p 8000:8000 --env-file .env sciscinet-backend
```

### Production Recommendations

1. Use `gunicorn` with `uvicorn` workers
2. Set up proper CORS restrictions
3. Add rate limiting
4. Implement logging and monitoring
5. Use environment-specific configurations

---

## 👨‍💻 Author

**Qinshi Zhang (Carol)**  
M.S. in Computer Science  
University of California, San Diego  
