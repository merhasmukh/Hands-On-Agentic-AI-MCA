# Unit 2: Agent Architectures, Memory & Tool Use - Hands-On

This directory contains Python scripts covering the core architectures and components of Agentic AI.

## Prerequisites
You will need the `google-genai`, `chromadb`, and `mcp` packages.

```bash
pip install google-genai chromadb mcp
export GEMINI_API_KEY="your-gemini-api-key"
```

## File Overview

### `1_react_agent.py`
**Covers:** 2.1 Core Agent Architectures & 2.2 Planning
- **What it does:** Implements the classic **ReAct (Reasoning and Acting)** loop entirely from scratch. The agent thinks, decides on an action, the system executes a fake search tool, and the observation is fed back to the agent until a final answer is reached.
- **Teaching tip:** Run this live and point out the `Thought -> Action -> Observation` sequence. This demystifies what "agents" actually are under the hood—just LLMs running in a recursive `while` or `for` loop combined with string parsing!

### `2_memory_and_rag.py`
**Covers:** 2.3 Memory & Knowledge Retrieval
- **What it does:** Demonstrates the foundation of **RAG (Retrieval-Augmented Generation)**. It manually chunks text, generates vector embeddings using an embedding model, computes cosine similarity to find the most relevant chunk, and injects it into a prompt.
- **Teaching tip:** Contrast this with simple prompting. Show students how the LLM relies on the injected text to answer the question, simulating "long-term memory" or a semantic database.

### `3_tool_calling.py`
**Covers:** 2.4 Tool Use & Function Calling
- **What it does:** Shows how an LLM can use external tools via **Function Calling**. It provides a Python weather function to the model, intercepts the model's request to use the tool, executes it locally, and returns the data for the model to compose a final answer.
- **Teaching tip:** Emphasize that the LLM *does not* execute the code. It just outputs a JSON-like request (e.g., "call `get_current_weather('London')`"), and the Python script handles execution and passes the results back.

### `2b_chromadb_rag.py`
**Covers:** 2.3 Memory & Knowledge Retrieval — Vector Database
- **What it does:** Upgrades the manual cosine-similarity approach in `2_memory_and_rag.py` to a real **ChromaDB** vector database. It creates a collection, adds 7 course documents with metadata, runs semantic queries, and demonstrates **metadata filtering** (e.g., "only search Unit-2 docs").
- **Teaching tip:** Run both `2_memory_and_rag.py` and `2b_chromadb_rag.py` back to back. Highlight that ChromaDB replaces the manual embedding loop and supports persistent storage, metadata filtering, and ANN (Approximate Nearest Neighbour) indexing — all needed at production scale.

### `4_mcp_tool_server.py`
**Covers:** 2.4 Tool Use — Model Context Protocol (MCP)
- **What it does:** Builds a **real MCP server** using the official `mcp` Python SDK with 3 tools (`get_course_info`, `calculate_grade`, `get_syllabus_overview`). It then simulates an agent client that discovers tools via `list_tools()` and calls them via `call_tool()` — matching the exact protocol used by Claude Desktop, Cursor, and Google AGY.
- **Teaching tip:** Run with the `--server` flag and connect it to Claude Desktop by adding it to `claude_desktop_config.json`. This gives students a live demonstration of how MCP powers real AI tool ecosystems.

## Instructions for Students
1. Run the scripts sequentially: `python 1_react_agent.py`
2. For `1_react_agent.py`, change the user question to something else and watch the agent fail gracefully or succeed based on the mock search capabilities.
3. For `3_tool_calling.py`, add a new tool (e.g., a simple calculator function `def add(a: int, b: int) -> int:`) and pass it to the `tools` list. Then, ask the agent a math question to see it trigger your new tool.
4. For `2b_chromadb_rag.py`, switch `EphemeralClient()` to `PersistentClient('./chroma_db')` and re-run — notice that the documents persist between runs!
5. For `4_mcp_tool_server.py`, first run the simulation demo, then try `python 4_mcp_tool_server.py --server` to start a real MCP server.
