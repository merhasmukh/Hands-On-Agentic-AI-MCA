# Hands-On Agentic AI (MCA)

This repository contains the syllabus and hands-on implementations for the Hands-On Agentic AI course. The concepts outlined below will be implemented one by one for the hands-on portion of the course.

## Course Syllabus (45 Theory Hours)

### Unit 1: Foundations of AI & Intelligent Agents (10 hrs)
| Subtopic | Hrs | Covers |
| :--- | :--- | :--- |
| **1.1 Evolution of AI & Anatomy of an Agent** | 2 | AI history, ML/DL/GenAI to Agentic AI, milestones (Turing Test, AlphaGo, GPT), AI Model vs AI System vs AI Agent |
| **1.2 Intelligent Agents: Concepts & Types** | 2 | Rational agents, PEAS framework, agent lifecycle, Simple Reflex/Model-Based/Goal-Based/Utility-Based/Learning/BDI agents |
| **1.3 Large Language Models** | 3 | Transformer intuition, tokenization, self-attention, context windows, pre-training, fine-tuning, RLHF, comparative overview of GPT/Claude/Gemini/Llama |
| **1.4 Prompt Engineering & Reasoning** | 2 | Zero/one/few-shot, Chain-of-Thought, Tree-of-Thought, self-consistency, reflection, hallucination |
| **1.5 Responsible AI Primer** | 1 | Bias, fairness, transparency, privacy — brief introduction (full depth deferred to Unit 4) |

### Unit 2: Agent Architectures, Memory & Tool Use (12 hrs)
| Subtopic | Hrs | Covers |
| :--- | :--- | :--- |
| **2.1 Core Agent Architectures** | 3 | ReAct, Plan-and-Execute, BDI, MRKL, Reflexion, system prompts & persona design |
| **2.2 Planning & Task Decomposition** | 2 | Hierarchical decomposition, goal prioritization, dynamic replanning, human-in-the-loop |
| **2.3 Memory & Knowledge Retrieval** | 4 | Working/episodic/semantic/long-term memory, embeddings, vector DBs (overview), RAG architecture, chunking |
| **2.4 Tool Use & Function Calling** | 3 | Function calling, JSON schema outputs, REST APIs, error handling, intro to MCP |

### Unit 3: Multi-Agent Systems, Frameworks & Orchestration (12 hrs)
| Subtopic | Hrs | Covers |
| :--- | :--- | :--- |
| **3.1 Multi-Agent System Design** | 3 | Orchestrator-Worker, Planner-Executor, Critic/Verifier agents, communication & coordination |
| **3.2 Agent Development Frameworks** | 4 | LangChain & LangGraph in depth; CrewAI, AutoGen, Semantic Kernel as comparative overview |
| **3.3 Workflow Orchestration** | 3 | DAGs, stateful workflows, conditional/iterative execution, checkpointing, HITL |
| **3.4 Multimodal & Domain Agents** | 2 | Vision-language models, document/coding/research/education/support assistants (applications overview) |

### Unit 4: Agent Design, Evaluation & Responsible AI (11 hrs)
| Subtopic | Hrs | Covers |
| :--- | :--- | :--- |
| **4.1 End-to-End Agent Design Methodology** | 2 | Requirement analysis, PEAS modelling, architecture/tool/memory selection, design documentation |
| **4.2 Evaluation & Quality Assurance** | 3 | Task completion metrics, hallucination detection, LLM-as-Judge, GAIA/AgentBench |
| **4.3 Enterprise AI Operations** | 2 | LLMOps/AgentOps, prompt injection, jailbreak awareness, guardrails, secure tool usage |
| **4.4 Responsible AI & Governance** | 2 | Bias mitigation, explainability, ISO/IEC 42001, NIST AI RMF, accountability |
| **4.5 Applications & Future Directions** | 2 | Cross-domain case studies (education, healthcare, finance, legal) — run as student seminar presentations |

## Methodology Highlights

- **Streamlined Content:** Consolidated repetitive topics to provide deeper focus on core concepts.
- **In-Depth Frameworks:** LangChain and LangGraph are covered in depth, while other frameworks (CrewAI, AutoGen, Semantic Kernel) are discussed comparatively.
- **Enterprise Ready:** Covers LLMOps, AgentOps, and Responsible AI Governance in Unit 4.
- **Hands-On Approach:** Theoretical concepts seamlessly translate into practical implementations in the labs.