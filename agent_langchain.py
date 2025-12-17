"""
LangChain Agent Implementation for SciSciNet
Uses ReAct agent with custom tools
"""

import os
import json
from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain.tools import Tool
from langchain_core.prompts import PromptTemplate

# Import analysis functions
from analysis.by_year import papers_by_year
from analysis.by_field import papers_by_field
from viz.vega import make_bar_chart
from viz.visualizer_agent import visualizer_self_check


# ============ Define Tools ============

def analyze_papers_by_year_tool(query: str) -> str:
    """
    Analyze papers grouped by publication year.
    Returns aggregated data showing paper count per year.
    """
    try:
        data = papers_by_year()
        # Convert to human-readable format
        result = "Papers by Year:\n"
        for item in data:
            result += f"  {item['year']}: {item['count']} papers\n"
        return result
    except Exception as e:
        return f"Error analyzing papers by year: {str(e)}"


def analyze_papers_by_field_tool(query: str) -> str:
    """
    Analyze papers grouped by research field.
    Returns aggregated data showing paper count per field.
    """
    try:
        data = papers_by_field()
        # Convert to human-readable format
        result = "Papers by Field:\n"
        for item in data:
            result += f"  {item['field']}: {item['count']} papers\n"
        return result
    except Exception as e:
        return f"Error analyzing papers by field: {str(e)}"


def create_visualization_tool(query: str) -> str:
    """
    Create a Vega-Lite visualization based on the query.
    Supports: papers by year, papers by field.
    Returns a Vega-Lite JSON specification.
    """
    try:
        query_lower = query.lower()
        
        # Determine which analysis to use
        if "year" in query_lower:
            data = papers_by_year()
            spec = make_bar_chart(
                data, x="year", y="count",
                title="Number of Papers by Year"
            )
        elif "field" in query_lower:
            data = papers_by_field()
            spec = make_bar_chart(
                data, x="field", y="count",
                title="Number of Papers by Field"
            )
        else:
            return "Error: Could not determine visualization type. Try asking about 'papers by year' or 'papers by field'."
        
        # Self-check
        checked_spec = visualizer_self_check(spec)
        
        return json.dumps(checked_spec, indent=2)
        
    except Exception as e:
        return f"Error creating visualization: {str(e)}"


# ============ Create LangChain Tools ============

tools = [
    Tool(
        name="analyze_papers_by_year",
        func=analyze_papers_by_year_tool,
        description="Use this tool when the user asks about papers grouped by publication year. Returns aggregated statistics showing how many papers were published each year."
    ),
    Tool(
        name="analyze_papers_by_field",
        func=analyze_papers_by_field_tool,
        description="Use this tool when the user asks about papers grouped by research field. Returns aggregated statistics showing how many papers are in each field."
    ),
    Tool(
        name="create_visualization",
        func=create_visualization_tool,
        description="Use this tool to create a Vega-Lite visualization. Supports visualizing papers by year or by field. Returns a JSON specification that can be rendered as an interactive chart."
    )
]


# ============ Create Agent ============

def create_sciscinet_agent():
    """
    Create a LangChain ReAct agent for SciSciNet analysis
    """
    
    # Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # Create prompt template for ReAct agent
    prompt_template = """You are a helpful AI assistant that analyzes scientific paper data.

You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Important guidelines:
- If the user asks for a visualization, use the create_visualization tool
- If the user asks for statistics or data, use the appropriate analysis tool
- Always provide clear, concise answers
- If you're unsure, ask clarifying questions

Begin!

Question: {input}
Thought: {agent_scratchpad}"""

    prompt = PromptTemplate.from_template(prompt_template)
    
    # Create ReAct agent
    agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )
    
    # Create agent executor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        max_iterations=5,
        handle_parsing_errors=True
    )
    
    return agent_executor


# ============ Main Function ============

def main():
    """
    Run interactive agent loop
    """
    print("\n" + "="*70)
    print("🤖 SciSciNet LangChain Agent")
    print("="*70)
    print("Ask questions about papers (e.g., 'show me papers by year')")
    print("Type 'exit' to quit\n")
    
    # Create agent
    agent_executor = create_sciscinet_agent()
    
    while True:
        try:
            # Get user input
            query = input("📝 Your question: ").strip()
            
            if query.lower() in ["exit", "quit", "q"]:
                print("\n👋 Goodbye!")
                break
            
            if not query:
                continue
            
            print("\n" + "-"*70)
            
            # Run agent
            result = agent_executor.invoke({"input": query})
            
            print("\n" + "-"*70)
            print(f"\n✅ Final Answer:\n{result['output']}\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


if __name__ == "__main__":
    main()