"""
LangGraph Agent Implementation
More advanced: maintains state, supports multi-step reasoning
"""

import os
import json
from typing import TypedDict, Annotated, Sequence
from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langchain.tools import tool
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

# Import analysis functions
from analysis.by_year import papers_by_year
from analysis.by_field import papers_by_field
from viz.vega import make_bar_chart
from viz.visualizer_agent import visualizer_self_check


# ============ Define Tools with @tool decorator ============

@tool
def get_papers_by_year() -> str:
    """
    Get statistics of papers grouped by publication year.
    Returns data showing paper count for each year.
    """
    try:
        data = papers_by_year()
        return json.dumps(data, indent=2)
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_papers_by_field() -> str:
    """
    Get statistics of papers grouped by research field.
    Returns data showing paper count for each field.
    """
    try:
        data = papers_by_field()
        return json.dumps(data, indent=2)
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def create_vega_visualization(analysis_type: str) -> str:
    """
    Create a Vega-Lite visualization.
    
    Args:
        analysis_type: Either "year" or "field"
        
    Returns:
        Vega-Lite JSON specification
    """
    try:
        if analysis_type == "year":
            data = papers_by_year()
            spec = make_bar_chart(
                data, x="year", y="count",
                title="Number of Papers by Year"
            )
        elif analysis_type == "field":
            data = papers_by_field()
            spec = make_bar_chart(
                data, x="field", y="count",
                title="Number of Papers by Field"
            )
        else:
            return json.dumps({"error": f"Unknown analysis type: {analysis_type}"})
        
        # Self-check
        checked_spec = visualizer_self_check(spec)
        return json.dumps(checked_spec, indent=2)
        
    except Exception as e:
        return json.dumps({"error": str(e)})


# ============ Define Agent State ============

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], "The messages in the conversation"]


# ============ Create LangGraph Agent ============

def create_langgraph_agent():
    """
    Create a LangGraph agent with tool calling
    """
    
    # Initialize LLM with tool binding
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
    
    tools = [get_papers_by_year, get_papers_by_field, create_vega_visualization]
    llm_with_tools = llm.bind_tools(tools)
    
    # Define agent node
    def call_model(state: AgentState):
        messages = state["messages"]
        response = llm_with_tools.invoke(messages)
        return {"messages": [response]}
    
    # Build graph
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("agent", call_model)
    workflow.add_node("tools", ToolNode(tools))
    
    # Define routing logic
    def should_continue(state: AgentState):
        messages = state["messages"]
        last_message = messages[-1]
        
        # If there are tool calls, continue to tools
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "tools"
        # Otherwise, end
        return END
    
    # Add edges
    workflow.set_entry_point("agent")
    workflow.add_conditional_edges("agent", should_continue)
    workflow.add_edge("tools", "agent")
    
    # Compile
    app = workflow.compile()
    
    return app


# ============ Main Function ============

def main():
    """
    Run interactive LangGraph agent loop
    """
    print("\n" + "="*70)
    print("🤖 SciSciNet LangGraph Agent")
    print("="*70)
    print("Multi-step reasoning with tool calling")
    print("Type 'exit' to quit\n")
    
    # Create agent
    agent = create_langgraph_agent()
    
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
            result = agent.invoke({
                "messages": [HumanMessage(content=query)]
            })
            
            # Extract final response
            final_message = result["messages"][-1]
            
            print("\n" + "-"*70)
            print(f"\n✅ Final Answer:\n{final_message.content}\n")
            
            # If there's a Vega spec in the response, print it
            if "{" in final_message.content and "$schema" in final_message.content:
                print("\n📊 Vega-Lite Specification Generated!")
                print("Paste this into https://vega.github.io/editor/\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


if __name__ == "__main__":
    main()