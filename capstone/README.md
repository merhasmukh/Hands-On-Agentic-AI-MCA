# Capstone Project: Build Your Domain AI Agent

## Overview

The capstone is your chance to synthesise everything you've learned across all 4 units into a **fully functional, deployable AI agent** for a real-world domain.

This is not just a coding exercise — it mirrors exactly how production AI teams build agents at companies like Google, Microsoft, and Anthropic.

---

## Project Brief

> **"Design, build, evaluate, and deploy a domain-specific AI agent using the full Agentic AI stack."**

Your agent must demonstrate mastery of:
- ✅ LangGraph stateful workflow (Unit 3)
- ✅ RAG memory with ChromaDB (Unit 2)
- ✅ At least 2 functional tools (Unit 2)
- ✅ LLM-as-Judge evaluation (Unit 4)
- ✅ FastAPI deployment endpoint (Unit 4)

---

## Domain Options

Pick **one** domain for your agent. You may propose a different domain with instructor approval.

| Domain | Example Agent | Sample Tools |
|--------|---------------|-------------|
| **Education** | MCA Course Assistant | `search_syllabus`, `generate_quiz`, `grade_answer` |
| **Healthcare** | Patient FAQ Bot | `lookup_symptom`, `find_nearby_clinic`, `check_drug_interaction` |
| **Legal** | Legal Research Assistant | `search_case_law`, `summarise_act`, `check_jurisdiction` |
| **Finance** | Personal Finance Advisor | `get_stock_price`, `calculate_emi`, `analyse_portfolio` |
| **HR** | Recruitment Screener | `search_job_descriptions`, `score_resume`, `schedule_interview` |

---

## Technical Requirements

### Mandatory Components

#### 1. Knowledge Base (RAG — Unit 2)
- Minimum **10 domain-specific documents** in ChromaDB
- Documents must have metadata (e.g., `category`, `source`)
- Retrieval must use Gemini embeddings (`text-embedding-004`)

#### 2. Tools (Unit 2)
- Implement **at least 2 Python functions** as tools
- At least 1 tool must call a real external source (web search, API, or file read)
- Tools must handle errors gracefully (try/except)

#### 3. LangGraph Workflow (Unit 3)
- Must have **at least 3 nodes** (e.g., classifier → retriever → generator)
- Must use **conditional edges** (routing logic)
- Must define a typed `AgentState`

#### 4. Evaluation (Unit 4)
- Implement an **LLM-as-Judge** evaluator
- Test at least **5 sample queries** and record scores
- Generate an evaluation report (can be printed to console)

#### 5. FastAPI Deployment (Unit 4)
- `GET /health` — health check
- `POST /chat` — main interaction endpoint
- Agent must be callable via `curl` or Postman

---

## Project Structure

```
capstone/
├── README.md                  ← Project documentation (this file)
├── starter_template.py        ← Starter code scaffold
├── your_agent/
│   ├── agent.py               ← LangGraph workflow
│   ├── knowledge_base.py      ← ChromaDB setup + documents
│   ├── tools.py               ← Custom tool implementations
│   ├── evaluator.py           ← LLM-as-Judge evaluation
│   └── server.py              ← FastAPI deployment
└── report.md                  ← Evaluation results + reflection
```

---

## Evaluation Rubric (100 marks)

| Dimension | Max Marks | Criteria |
|-----------|-----------|----------|
| **Architecture & Design** | 20 | Clear LangGraph graph, well-defined AgentState, logical node design |
| **Knowledge Base (RAG)** | 20 | Quality of documents, embedding pipeline, retrieval accuracy |
| **Tool Use** | 20 | Tools are functional, error-handled, and genuinely useful |
| **Evaluation** | 20 | LLM-as-Judge implemented, ≥5 test cases, results in report.md |
| **Deployment** | 10 | FastAPI runs locally, endpoints respond correctly |
| **Code Quality** | 10 | Readable code, comments, docstrings, no hardcoded secrets |

### Grade Mapping
| Marks | Grade |
|-------|-------|
| 90–100 | O (Outstanding) |
| 80–89  | A+ |
| 70–79  | A |
| 60–69  | B+ |
| 50–59  | B |
| < 50   | F |

---

## Deliverables

Submit as a **GitHub repository** with:

- [ ] All source code in the `your_agent/` folder
- [ ] A `requirements.txt` with all dependencies
- [ ] A `report.md` with:
  - Domain chosen and rationale (½ page)
  - Architecture diagram (can be a text diagram)
  - Evaluation results table (all 5 test queries + LLM-Judge scores)
  - Reflection: What would you improve with more time? (½ page)
- [ ] A short **demo video** (2–3 min) showing the agent running locally

---

## Timeline

| Week | Milestone |
|------|-----------|
| Week 1 | Domain selection, knowledge base design, ChromaDB setup |
| Week 2 | Tool implementation, LangGraph workflow |
| Week 3 | LLM-as-Judge evaluation, FastAPI server |
| Week 4 | Testing, bug fixing, report writing, demo video |

---

## Getting Started

1. Copy `starter_template.py` and rename it to `agent.py`
2. Fill in all the `# TODO` sections
3. Run with: `python agent.py`
4. Then add the FastAPI server: `python server.py --server`

---

## Tips for a Great Capstone

> **Keep it real.** Use actual domain documents (course PDFs, Wikipedia pages, official websites) — not Lorem Ipsum.

> **Test edge cases.** What happens when a user asks something out-of-domain? Your agent should handle this gracefully.

> **Document your design decisions.** The `report.md` is 20% of your grade.

> **Start with the LangGraph graph on paper.** Draw nodes and edges before coding.

---

## Academic Integrity

- You may use AI tools (Gemini, Copilot, etc.) to assist with coding, but all code must be understood and explained by you.
- You must be able to walk through your code in a viva.
- Submissions that are copy-pasted from the internet without modification will receive zero marks.

---

*Good luck — you're building the future of AI!* 🚀
