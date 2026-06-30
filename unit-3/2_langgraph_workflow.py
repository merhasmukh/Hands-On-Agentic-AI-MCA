"""
Unit 3.3: Workflow Orchestration (LangGraph)
Demonstrates a basic stateful workflow (DAG) using LangGraph.
We build a system that evaluates a user's task, routes it to the appropriate solver, and generates a result.
"""
import os
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Define the State
# The State is the memory passed between nodes in the graph. 
# Every node can read and update this state.
class AgentState(TypedDict):
    task: str
    category: str
    result: str

# 2. Define the Nodes (Functions that process the state)
def router_node(state: AgentState):
    """Determines what kind of task this is."""
    print("-> Router Node executing...")
    task = state["task"]
    # Simple keyword routing (could be replaced with an LLM call for semantic routing)
    if "math" in task.lower() or "calculate" in task.lower() or "+" in task or "*" in task:
        return {"category": "math"}
    else:
        return {"category": "general"}

def math_solver_node(state: AgentState):
    """Solves math problems."""
    print("-> Math Solver Node executing...")
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    response = llm.invoke(f"Solve this math problem step-by-step: {state['task']}")
    return {"result": response.content}

def general_solver_node(state: AgentState):
    """Solves general queries."""
    print("-> General Solver Node executing...")
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    response = llm.invoke(f"Answer this query in one sentence: {state['task']}")
    return {"result": response.content}

# 3. Define Routing Logic (Conditional Edges)
def route_to_solver(state: AgentState):
    """Returns the name of the next node based on the category."""
    if state["category"] == "math":
        return "math_solver"
    else:
        return "general_solver"

def run_langgraph_demo():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set the GEMINI_API_KEY environment variable.")
        return

    print("--- 1. Building the Graph ---")
    # Initialize the graph with our state schema
    workflow = StateGraph(AgentState)
    
    # Add our function nodes to the graph
    workflow.add_node("router", router_node)
    workflow.add_node("math_solver", math_solver_node)
    workflow.add_node("general_solver", general_solver_node)
    
    # Define the starting point
    workflow.set_entry_point("router")
    
    # Add conditional edges from the router to the specific solvers
    workflow.add_conditional_edges(
        "router",
        route_to_solver,
        {
            "math_solver": "math_solver",
            "general_solver": "general_solver"
        }
    )
    
    # Both solvers lead to the end of the graph
    workflow.add_edge("math_solver", END)
    workflow.add_edge("general_solver", END)
    
    # Compile the graph into an executable application
    app = workflow.compile()
    print("Graph compiled successfully!\n")
    
    # Test 1: Math Task
    print("--- 2. Executing Math Task ---")
    math_result = app.invoke({"task": "Calculate 15 * 4 plus 10"})
    print(f"Final Result:\n{math_result['result']}\n")
    
    # Test 2: General Task
    print("--- 3. Executing General Task ---")
    general_result = app.invoke({"task": "Who wrote the play Hamlet?"})
    print(f"Final Result:\n{general_result['result']}\n")

if __name__ == "__main__":
    run_langgraph_demo()
