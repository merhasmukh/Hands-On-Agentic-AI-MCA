# Hands-On Agentic AI (MCA)

This repository contains the syllabus and hands-on implementations for the Hands-On Agentic AI course. The concepts outlined below will be implemented one by one for the hands-on portion of the course.

## Course Syllabus (45 Theory Hours)

### Unit 1: Foundations of AI & Intelligent Agents (10 hrs)
| Subtopic | Hrs | Covers | Lab |
| :--- | :--- | :--- | :--- |
| **1.1 Evolution of AI & Anatomy of an Agent** | 2 | AI history, ML/DL/GenAI to Agentic AI, milestones (Turing Test, AlphaGo, GPT), AI Model vs AI System vs AI Agent | — |
| **1.2 Intelligent Agents: Concepts & Types** | 2 | Rational agents, PEAS framework, agent lifecycle, Simple Reflex/Model-Based/Goal-Based/Utility-Based/Learning/BDI agents | `1_intelligent_agents.py` |
| **1.3 Large Language Models** | 3 | Transformer intuition, tokenization, self-attention, context windows, pre-training, fine-tuning, RLHF, comparative overview of GPT/Claude/Gemini/Llama | `2_llm_basics.py` · `4_fine_tuning.py` ⭐ |
| **1.4 Prompt Engineering & Reasoning** | 2 | Zero/one/few-shot, Chain-of-Thought, Tree-of-Thought, self-consistency, reflection, hallucination | `3_prompt_engineering.py` |
| **1.5 Responsible AI Primer** | 1 | Bias, fairness, transparency, privacy — brief introduction (full depth deferred to Unit 4) | — |

### Unit 2: Agent Architectures, Memory & Tool Use (12 hrs)
| Subtopic | Hrs | Covers | Lab |
| :--- | :--- | :--- | :--- |
| **2.1 Core Agent Architectures** | 3 | ReAct, Plan-and-Execute, BDI, MRKL, Reflexion, system prompts & persona design | `1_react_agent.py` |
| **2.2 Planning & Task Decomposition** | 2 | Hierarchical decomposition, goal prioritization, dynamic replanning, human-in-the-loop | `1_react_agent.py` |
| **2.3 Memory & Knowledge Retrieval** | 4 | Working/episodic/semantic/long-term memory, embeddings, vector DBs, RAG architecture, chunking, ChromaDB hands-on | `2_memory_and_rag.py` · `2b_chromadb_rag.py` ⭐ |
| **2.4 Tool Use & Function Calling** | 3 | Function calling, JSON schema outputs, REST APIs, error handling, MCP protocol & server design | `3_tool_calling.py` · `4_mcp_tool_server.py` ⭐ |

### Unit 3: Multi-Agent Systems, Frameworks & Orchestration (12 hrs)
| Subtopic | Hrs | Covers | Lab |
| :--- | :--- | :--- | :--- |
| **3.1 Multi-Agent System Design** | 3 | Orchestrator-Worker, Planner-Executor, Critic/Verifier agents, communication & coordination | `3_multi_agent_critic.py` |
| **3.2 Agent Development Frameworks** | 4 | LangChain & LangGraph in depth; CrewAI, AutoGen, Semantic Kernel as comparative overview | `1_langchain_basics.py` · `2_langgraph_workflow.py` |
| **3.3 Workflow Orchestration** | 3 | DAGs, stateful workflows, conditional/iterative execution, checkpointing, HITL | `2_langgraph_workflow.py` |
| **3.4 Multimodal & Domain Agents** | 2 | Vision-language models, document/coding/research/education/support assistants (applications overview) | `4_multimodal_agent.py` |

### Unit 4: Agent Design, Evaluation & Responsible AI (11 hrs)
| Subtopic | Hrs | Covers | Lab |
| :--- | :--- | :--- | :--- |
| **4.1 End-to-End Agent Design Methodology** | 2 | Requirement analysis, PEAS modelling, architecture/tool/memory selection, design documentation | `capstone/starter_template.py` |
| **4.2 Evaluation & Quality Assurance** | 3 | Task completion metrics, hallucination detection, LLM-as-Judge, GAIA/AgentBench | `1_llm_as_judge.py` |
| **4.3 Enterprise AI Operations** | 2 | LLMOps/AgentOps, prompt injection, jailbreak awareness, guardrails, secure tool usage, REST API deployment | `2_prompt_injection_guardrails.py` · `4_agent_deployment.py` ⭐ |
| **4.4 Responsible AI & Governance** | 2 | Bias mitigation, explainability, ISO/IEC 42001, NIST AI RMF, accountability | `3_safety_settings.py` |
| **4.5 Applications & Future Directions** | 2 | Cross-domain case studies (education, healthcare, finance, legal) — run as student seminar presentations | `capstone/` ⭐ |

---

## Hands-On Labs (17 Labs)

| # | Unit | Lab File | Syllabus Topic | Key Concepts Covered |
|---|------|----------|----------------|----------------------|
| 1 | 1 | [`1_intelligent_agents.py`](./unit-1/1_intelligent_agents.py) | 1.2 Intelligent Agents | Simple Reflex Agent, Model-Based Agent, PEAS, agent state |
| 2 | 1 | [`2_llm_basics.py`](./unit-1/2_llm_basics.py) | 1.3 LLMs | Gemini client, `temperature`, `system_instruction`, persona |
| 3 | 1 | [`3_prompt_engineering.py`](./unit-1/3_prompt_engineering.py) | 1.4 Prompt Engineering | Zero-shot, few-shot, Chain-of-Thought, reasoning |
| 4 | 1 | [`4_fine_tuning.py`](./unit-1/4_fine_tuning.py) ⭐ | 1.3 LLMs — Fine-Tuning | LoRA intuition, Gemini tuning API, training data, base vs. tuned comparison |
| 5 | 2 | [`1_react_agent.py`](./unit-2/1_react_agent.py) | 2.1 Architectures · 2.2 Planning | ReAct loop, Thought→Action→Observation, dynamic replanning |
| 6 | 2 | [`2_memory_and_rag.py`](./unit-2/2_memory_and_rag.py) | 2.3 Memory & RAG | Manual chunking, `text-embedding-004`, cosine similarity, retrieval |
| 7 | 2 | [`2b_chromadb_rag.py`](./unit-2/2b_chromadb_rag.py) ⭐ | 2.3 Memory — Vector DB | ChromaDB, ANN search, metadata filtering, persistent vs. ephemeral store |
| 8 | 2 | [`3_tool_calling.py`](./unit-2/3_tool_calling.py) | 2.4 Tool Use | Function calling, JSON schema, tool execution loop |
| 9 | 2 | [`4_mcp_tool_server.py`](./unit-2/4_mcp_tool_server.py) ⭐ | 2.4 Tool Use — MCP | MCP protocol, `list_tools()`, `call_tool()`, stdio transport, tool manifest |
| 10 | 3 | [`1_langchain_basics.py`](./unit-3/1_langchain_basics.py) | 3.2 Frameworks | LangChain LCEL, Prompt → LLM → Parser chain, model swapping |
| 11 | 3 | [`2_langgraph_workflow.py`](./unit-3/2_langgraph_workflow.py) | 3.2–3.3 LangGraph · Orchestration | StateGraph, TypedDict state, conditional edges, DAG routing |
| 12 | 3 | [`3_multi_agent_critic.py`](./unit-3/3_multi_agent_critic.py) | 3.1 Multi-Agent Design | Generator-Critic pattern, agent personas, iterative refinement |
| 13 | 3 | [`4_multimodal_agent.py`](./unit-3/4_multimodal_agent.py) | 3.4 Multimodal Agents | Vision-language model, image + text prompt, domain agents |
| 14 | 4 | [`1_llm_as_judge.py`](./unit-4/1_llm_as_judge.py) | 4.2 Evaluation | LLM-as-Judge, scoring rubric, hallucination detection |
| 15 | 4 | [`2_prompt_injection_guardrails.py`](./unit-4/2_prompt_injection_guardrails.py) | 4.3 Enterprise AI Ops | Prompt injection, input guardrail, latency vs. security trade-off |
| 16 | 4 | [`3_safety_settings.py`](./unit-4/3_safety_settings.py) | 4.4 Responsible AI | API safety settings, harm categories, block thresholds, NIST AI RMF |
| 17 | 4 | [`4_agent_deployment.py`](./unit-4/4_agent_deployment.py) ⭐ | 4.3 Enterprise AI Ops — Deployment | FastAPI, REST endpoints, Pydantic, CORS, Swagger UI, Local→Docker→Cloud Run |

> ⭐ = New labs added to fill identified gaps (fine-tuning, vector DB, MCP, deployment)

---

## Capstone Project

The [`capstone/`](./capstone/) folder contains the **final integrative project** for the course.

Students pick a real-world domain (Education, Healthcare, Legal, Finance, or HR) and build an end-to-end AI agent that demonstrates mastery across all 4 units:

| Component | Requirement | Unit |
|-----------|-------------|------|
| 📚 Knowledge Base | RAG with ChromaDB (≥10 domain documents) | 2 |
| 🔧 Tools | At least 2 functional custom tools | 2 |
| 🔀 Workflow | LangGraph graph (≥3 nodes + conditional routing) | 3 |
| ⚖️ Evaluation | LLM-as-Judge with ≥5 test cases + report | 4 |
| 🌐 Deployment | FastAPI `/health` + `/chat` endpoints | 4 |

See [`capstone/README.md`](./capstone/README.md) for the full spec, rubric (100 marks), 4-week timeline, and submission checklist.

---

## Methodology Highlights

- **Streamlined Content:** Consolidated repetitive topics to provide deeper focus on core concepts.
- **In-Depth Frameworks:** LangChain and LangGraph are covered in depth; CrewAI, AutoGen, and Semantic Kernel are discussed comparatively.
- **Enterprise Ready:** Covers LLMOps, AgentOps, Responsible AI Governance, and REST API deployment in Unit 4.
- **Hands-On Approach:** Every syllabus subtopic maps to at least one lab — 17 labs across 4 units.
- **Future-Ready Additions:** Fine-tuning (LoRA), ChromaDB vector store, MCP protocol, and FastAPI deployment bridge the gap between classroom and industry.
- **Integrative Capstone:** Students synthesise all 4 units into a production-grade domain agent with evaluation and deployment.