# Unit 3: Multi-Agent Systems, Frameworks & Orchestration - Hands-On

This directory contains scripts demonstrating the use of modern agent frameworks (LangChain/LangGraph) and multi-agent coordination patterns.

## Prerequisites
You will need to install LangChain, LangGraph, and the Google GenAI integrations.

```bash
pip install google-genai langchain langchain-google-genai langgraph requests pillow
export GEMINI_API_KEY="your-gemini-api-key"
```

## File Overview

### `1_langchain_basics.py`
**Covers:** 3.2 Agent Development Frameworks (LangChain)
- **What it does:** Demonstrates the core building blocks of LangChain: Prompts, Models, and Output Parsers. It uses LangChain Expression Language (LCEL) to pipe these components together into a cohesive chain (`prompt | llm | parser`).
- **Teaching tip:** Explain that LangChain provides a standardized interface so developers can swap models (e.g., from Gemini to OpenAI) without rewriting their prompts and parsers.

### `2_langgraph_workflow.py`
**Covers:** 3.3 Workflow Orchestration (LangGraph)
- **What it does:** Builds a **Directed Acyclic Graph (DAG)** workflow. It defines a "State" that gets passed around between nodes (Python functions). A Router node inspects the task and dynamically routes it to either a Math Solver node or a General Solver node using conditional edges.
- **Teaching tip:** This is the industry standard for production agents. Emphasize how this avoids infinite loops (common in pure ReAct agents) by forcing execution down predefined, controlled, and deterministic paths.

### `3_multi_agent_critic.py`
**Covers:** 3.1 Multi-Agent System Design
- **What it does:** Implements a simple **Generator-Critic** (or Planner-Executor) pattern. One agent (prompted as a Junior Developer) generates draft code, and its output is immediately piped to a second agent (prompted as a Senior Engineer) for review and critique.
- **Teaching tip:** Have students try modifying the script to pass the Critic's feedback *back* to the Generator for a second revision to simulate a full autonomous iterative loop.

### `4_multimodal_agent.py`
**Covers:** 3.4 Multimodal & Domain Agents
- **What it does:** Demonstrates how agents can perceive beyond text. It downloads an image from the internet and passes both the image bytes and a text prompt to a vision-language model.
- **Teaching tip:** Discuss how this enables Domain Agents, such as Document Assistants that can "read" charts, or Support Agents that can review user screenshots of bugs.

## Instructions for Students
1. Ensure all packages are installed (`pip install -r requirements.txt` if you extracted the commands above).
2. Run the LangGraph script (`python 2_langgraph_workflow.py`) to see how the graph routes different tasks dynamically!
