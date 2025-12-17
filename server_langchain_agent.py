"""
FastAPI Server with Strict Question Validation
Only answers: "papers by year" or "papers by field"
"""

import os
import json
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from analysis.by_year import papers_by_year
from analysis.by_field import papers_by_field
from viz.vega import make_bar_chart
from viz.visualizer_agent import visualizer_self_check


# ============ FastAPI App ============

app = FastAPI(title="SciSciNet LLM Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Models
class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    reply: str
    vegaSpec: dict


# Simple keyword-based classification
def classify_question(question: str) -> str:
    """
    Classify question into: "year", "field", or "unknown"
    """
    question_lower = question.lower()
    
    # Check for "year" keywords
    year_keywords = ["year", "time", "timeline", "over time", "annual", "yearly"]
    if any(keyword in question_lower for keyword in year_keywords):
        return "year"
    
    # Check for "field" keywords
    field_keywords = ["field", "area", "domain", "topic", "subject", "discipline"]
    if any(keyword in question_lower for keyword in field_keywords):
        return "field"
    
    return "unknown"


# Routes
@app.get("/")
def root():
    return {
        "message": "SciSciNet LLM Agent API",
        "status": "running",
        "supported_queries": [
            "Show me papers by year",
            "Show me papers by field"
        ]
    }


@app.post("/ask", response_model=AskResponse)
def ask_question(req: AskRequest):
    question = req.question
    
    print("\n" + "="*60)
    print(f"📝 Question: {question}")
    
    # Classify the question
    question_type = classify_question(question)
    print(f"🔍 Classification: {question_type}")
    
    try:
        if question_type == "year":
            # Handle "papers by year"
            print("📊 Fetching papers by year...")
            data = papers_by_year()
            spec = make_bar_chart(
                data, x="year", y="count",
                title="Number of Papers by Year"
            )
            checked_spec = visualizer_self_check(spec)
            
            reply = "I've created a visualization showing the number of papers published each year!"
            
            print(f"✅ Success: {len(data)} years of data")
            print("="*60 + "\n")
            
            return AskResponse(
                reply=reply,
                vegaSpec=checked_spec
            )
        
        elif question_type == "field":
            # Handle "papers by field"
            print("📊 Fetching papers by field...")
            data = papers_by_field()
            spec = make_bar_chart(
                data, x="field", y="count",
                title="Number of Papers by Field"
            )
            checked_spec = visualizer_self_check(spec)
            
            reply = "I've created a visualization showing the number of papers in each research field!"
            
            print(f"✅ Success: {len(data)} fields")
            print("="*60 + "\n")
            
            return AskResponse(
                reply=reply,
                vegaSpec=checked_spec
            )
        
        else:
            # Unknown question - provide guidance
            print("❌ Unknown question type")
            print("="*60 + "\n")
            
            return AskResponse(
                reply=(
                    "Sorry, I can only answer questions about papers by year or by field. "
                    "Try asking:\n"
                    "• 'Show me the number of papers by year'\n"
                    "• 'Show me the number of papers by field'"
                ),
                vegaSpec={}
            )
    
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        print("="*60 + "\n")
        
        return AskResponse(
            reply=f"Sorry, I encountered an error: {str(e)}",
            vegaSpec={}
        )


if __name__ == "__main__":
    import uvicorn
    
    print("\n" + "="*60)
    print("🚀 Starting SciSciNet API")
    print("="*60)
    print("📍 URL: http://localhost:8000")
    print("📖 Docs: http://localhost:8000/docs")
    print("\n✅ Supported queries:")
    print("   • Show me papers by year")
    print("   • Show me papers by field")
    print("="*60 + "\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")