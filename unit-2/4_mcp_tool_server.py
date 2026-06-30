"""
Unit 2.4 (Extended): Model Context Protocol (MCP) — Tool Server & Agent Client

Gap filled: The syllabus mentions MCP in section 2.4 but no hands-on lab existed.
This lab builds a real MCP server using the official `mcp` Python SDK, then
connects to it from an agent client — exactly how tools like Claude Desktop,
Cursor, and Google's Antigravity IDE integrate external tools.

What is MCP?
  MCP (Model Context Protocol) is an open protocol (released by Anthropic, 2024)
  that standardises how AI agents connect to external data sources and tools.
  Instead of every agent implementing custom tool integrations, MCP servers
  expose a standard "tool manifest" that any compatible agent can discover and call.

  Think of it like: USB-C for AI tools.
    - WITHOUT MCP: Each agent hardcodes its own custom API integrations.
    - WITH MCP:    Any MCP-compatible agent can plug into any MCP server.

Architecture:
  ┌──────────────────┐   MCP Protocol   ┌──────────────────────┐
  │   MCP Client     │ ◄──────────────► │   MCP Server         │
  │ (This agent/LLM) │   (stdio/SSE)    │ (our tool server)    │
  └──────────────────┘                  └──────────────────────┘
                                          ├── Tool: get_course_info
                                          ├── Tool: calculate_grade
                                          └── Tool: get_syllabus_unit

Install:
    pip install mcp google-genai
"""
import os
import json
import asyncio
from google import genai

# ─────────────────────────────────────────────────────────────────────────────
# PART A: THE MCP SERVER
# (In production, this runs as a separate process. Here we run it in the
#  same script using asyncio for demonstration purposes.)
# ─────────────────────────────────────────────────────────────────────────────

try:
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    from mcp import types as mcp_types
    MCP_AVAILABLE = True
except ImportError:
    MCP_AVAILABLE = False
    print("[WARNING] `mcp` package not installed. Showing conceptual demo only.")
    print("          Run: pip install mcp\n")


# ── Tool Implementations (the actual logic behind our MCP tools) ──────────────

COURSE_DATA = {
    "unit-1": {"title": "Foundations of AI & Intelligent Agents", "hours": 10, "labs": 3},
    "unit-2": {"title": "Agent Architectures, Memory & Tool Use", "hours": 12, "labs": 4},
    "unit-3": {"title": "Multi-Agent Systems, Frameworks & Orchestration", "hours": 12, "labs": 4},
    "unit-4": {"title": "Agent Design, Evaluation & Responsible AI", "hours": 11, "labs": 4},
}

GRADE_THRESHOLDS = {
    "O":  90, "A+": 80, "A": 70,
    "B+": 60, "B":  50, "F": 0
}


def tool_get_course_info(unit_name: str) -> dict:
    """Return details about a specific course unit."""
    unit_name = unit_name.lower().strip()
    if unit_name in COURSE_DATA:
        data = COURSE_DATA[unit_name]
        return {
            "unit": unit_name,
            "title": data["title"],
            "theory_hours": data["hours"],
            "lab_count": data["labs"],
            "status": "found"
        }
    return {"status": "not_found", "message": f"Unit '{unit_name}' not found. Try: unit-1, unit-2, unit-3, unit-4"}


def tool_calculate_grade(score: float) -> dict:
    """Calculate the letter grade for a given score (0-100)."""
    if not 0 <= score <= 100:
        return {"error": "Score must be between 0 and 100"}
    for grade, threshold in GRADE_THRESHOLDS.items():
        if score >= threshold:
            return {"score": score, "grade": grade, "passed": grade != "F"}
    return {"score": score, "grade": "F", "passed": False}


def tool_get_syllabus_overview() -> dict:
    """Return the complete syllabus overview with all units."""
    total_hours = sum(u["hours"] for u in COURSE_DATA.values())
    total_labs  = sum(u["labs"]  for u in COURSE_DATA.values())
    return {
        "course_name": "Hands-On Agentic AI",
        "total_theory_hours": total_hours,
        "total_labs": total_labs,
        "units": list(COURSE_DATA.keys())
    }


# ── MCP Server Definition ─────────────────────────────────────────────────────

def build_mcp_server() -> "Server":
    """Build and configure the MCP server with our tools."""
    app = Server("mca-course-assistant")

    @app.list_tools()
    async def list_tools() -> list[mcp_types.Tool]:
        """MCP servers MUST implement list_tools() — agents call this to discover capabilities."""
        return [
            mcp_types.Tool(
                name="get_course_info",
                description="Get information about a specific unit of the Agentic AI course (unit-1 through unit-4).",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "unit_name": {
                            "type": "string",
                            "description": "The unit identifier, e.g. 'unit-1', 'unit-2'"
                        }
                    },
                    "required": ["unit_name"]
                }
            ),
            mcp_types.Tool(
                name="calculate_grade",
                description="Calculate the letter grade (O/A+/A/B+/B/F) for a given numeric score.",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "score": {
                            "type": "number",
                            "description": "Numeric score between 0 and 100"
                        }
                    },
                    "required": ["score"]
                }
            ),
            mcp_types.Tool(
                name="get_syllabus_overview",
                description="Get a complete overview of the course syllabus including all units.",
                inputSchema={
                    "type": "object",
                    "properties": {}
                }
            ),
        ]

    @app.call_tool()
    async def call_tool(name: str, arguments: dict) -> list[mcp_types.TextContent]:
        """MCP servers MUST implement call_tool() — agents call this to execute a tool."""
        if name == "get_course_info":
            result = tool_get_course_info(arguments["unit_name"])
        elif name == "calculate_grade":
            result = tool_calculate_grade(arguments["score"])
        elif name == "get_syllabus_overview":
            result = tool_get_syllabus_overview()
        else:
            result = {"error": f"Unknown tool: {name}"}

        return [mcp_types.TextContent(type="text", text=json.dumps(result, indent=2))]

    return app


# ─────────────────────────────────────────────────────────────────────────────
# PART B: THE AGENT CLIENT (uses the tools above via a simulated MCP call)
# ─────────────────────────────────────────────────────────────────────────────

def simulate_mcp_agent():
    """
    Simulates an AI agent using MCP tools.

    In production, the agent would:
    1. Connect to the MCP server process via stdio or SSE transport
    2. Call list_tools() to discover available tools
    3. Ask the LLM which tool to use for a given query
    4. Call that tool and pass the result back to the LLM

    Here we simulate this flow directly using our tool functions.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Please set the GEMINI_API_KEY environment variable.")
        return

    client = genai.Client(api_key=api_key)

    print("\n--- SIMULATED MCP AGENT DEMO ---\n")

    # The tools our agent knows about (mimics list_tools() discovery)
    available_tools = [
        {
            "name": "get_course_info",
            "description": "Get information about a specific course unit (unit-1 to unit-4)",
            "schema": {"unit_name": "string"}
        },
        {
            "name": "calculate_grade",
            "description": "Calculate letter grade for a numeric score",
            "schema": {"score": "number"}
        },
        {
            "name": "get_syllabus_overview",
            "description": "Get complete syllabus overview",
            "schema": {}
        }
    ]

    # User questions the agent will answer
    questions = [
        "How many theory hours does unit-2 cover?",
        "If a student scores 73, what grade do they get?",
        "Give me a summary of this entire course.",
    ]

    for question in questions:
        print(f"🧑 Student: {question}")

        # Step 1: Ask LLM which tool to use and with what arguments
        tool_selection_prompt = f"""You are a course assistant. You have access to these tools:

{json.dumps(available_tools, indent=2)}

Student question: "{question}"

Respond with ONLY a JSON object specifying which tool to call:
{{"tool": "<tool_name>", "args": {{<arguments>}}}}

If no tool is needed, respond: {{"tool": null, "args": {{}}}}"""

        selection_response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=tool_selection_prompt
        )

        # Parse the LLM's tool selection
        try:
            raw = selection_response.text.strip().strip("```json").strip("```").strip()
            tool_call = json.loads(raw)
        except json.JSONDecodeError:
            tool_call = {"tool": None, "args": {}}

        print(f"🔧 Tool Selected: {tool_call.get('tool', 'none')} | Args: {tool_call.get('args', {})}")

        # Step 2: Execute the selected tool (simulates MCP call_tool())
        tool_name = tool_call.get("tool")
        tool_args = tool_call.get("args", {})
        tool_result = {}

        if tool_name == "get_course_info":
            tool_result = tool_get_course_info(tool_args.get("unit_name", ""))
        elif tool_name == "calculate_grade":
            tool_result = tool_calculate_grade(float(tool_args.get("score", 0)))
        elif tool_name == "get_syllabus_overview":
            tool_result = tool_get_syllabus_overview()

        print(f"📦 Tool Result: {json.dumps(tool_result)}")

        # Step 3: Generate final answer using the tool result as context
        final_prompt = f"""Answer the student's question using the tool result provided.

Student Question: {question}
Tool Result: {json.dumps(tool_result, indent=2)}

Give a clear, friendly answer in 1-2 sentences."""

        final_response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=final_prompt
        )
        print(f"🤖 Agent Answer: {final_response.text.strip()}\n")
        print("─" * 60)


# ─────────────────────────────────────────────────────────────────────────────
# MCP SERVER (run in standalone mode)
# ─────────────────────────────────────────────────────────────────────────────

async def run_server():
    """Run the MCP server over stdio — for use with Claude Desktop, Cursor, etc."""
    if not MCP_AVAILABLE:
        print("Install the mcp package first: pip install mcp")
        return
    server = build_mcp_server()
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


# ─────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import sys

    if "--server" in sys.argv:
        # Run as a real MCP server (connect this to Claude Desktop or Cursor)
        print("Starting MCP Server in stdio mode...")
        print("Add this to your claude_desktop_config.json or mcp_servers.json:")
        print(f'  "mca-course": {{"command": "python", "args": ["{__file__}", "--server"]}}')
        asyncio.run(run_server())
    else:
        # Run the agent simulation demo
        print("=" * 60)
        print("  Unit 2.4 (Extended): Model Context Protocol (MCP) Lab")
        print("=" * 60)
        print("""
CONCEPTUAL OVERVIEW:
  MCP (Model Context Protocol) standardises how agents connect to tools.
  
  How it works:
    1. You write an MCP SERVER  → defines tools (like get_course_info)
    2. Any MCP CLIENT connects  → discovers tools via list_tools()
    3. Agent decides which tool to call and sends call_tool() request
    4. Server executes and returns structured results

  Real-world MCP clients: Claude Desktop, Cursor, Google AGY, VS Code Copilot
  
  Run this file as a real MCP server:
    python 4_mcp_tool_server.py --server
        """)
        simulate_mcp_agent()
        print("\n✅ MCP Lab Complete!")
        print("   Teaching Tip: Run with --server flag and connect it to")
        print("   Claude Desktop by adding it to claude_desktop_config.json")
        print("   This shows students how MCP powers real AI tool ecosystems.\n")
