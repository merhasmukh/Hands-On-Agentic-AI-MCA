"""
Capstone Project — Starter Template
====================================
Domain: [FILL IN YOUR DOMAIN — e.g. Education, Healthcare, Legal, Finance, HR]
Student: [YOUR NAME]
Roll No: [YOUR ROLL NUMBER]

Instructions:
  1. Fill in every section marked # TODO
  2. Add your domain-specific documents to KNOWLEDGE_BASE
  3. Implement your 2+ tools in the Tools section
  4. Complete the LangGraph workflow
  5. Run the evaluator against 5 test queries
  6. Add FastAPI server (see unit-4/4_agent_deployment.py for reference)

Run: python starter_template.py
"""
import os
import json
import chromadb
from chromadb.utils import embedding_functions
from typing import TypedDict, Optional
from google import genai
from langgraph.graph import StateGraph, END


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 1: CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════

DOMAIN       = "TODO: Write your domain here (e.g., Education)"
AGENT_NAME   = "TODO: Name your agent (e.g., MCA Course Assistant)"
GEMINI_MODEL = "gemini-2.5-flash"

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 2: KNOWLEDGE BASE (RAG — Unit 2)
# Minimum 10 domain-specific documents required.
# ═══════════════════════════════════════════════════════════════════════════════

KNOWLEDGE_BASE = [
    # TODO: Add at least 10 domain-specific documents below.
    # Format: {"id": "unique_id", "text": "document content", "metadata": {"category": "...", "source": "..."}}
    #
    # Example (Education domain):
    {
        "id": "kb_001",
        "text": "TODO: Replace this with your first domain document.",
        "metadata": {"category": "general", "source": "your_source"}
    },
    {
        "id": "kb_002",
        "text": "TODO: Replace this with your second domain document.",
        "metadata": {"category": "general", "source": "your_source"}
    },
    # Add at least 8 more documents...
]


class GeminiEmbeddingFunction(embedding_functions.EmbeddingFunction):
    """Custom ChromaDB embedding function using Gemini."""
    def __init__(self, client):
        self._client = client

    def __call__(self, input: list[str]) -> list[list[float]]:
        result = self._client.models.embed_content(
            model="text-embedding-004",
            contents=input
        )
        return [e.values for e in result.embeddings]


def setup_knowledge_base(client: genai.Client) -> chromadb.Collection:
    """Set up ChromaDB collection and populate with domain documents."""
    embed_fn = GeminiEmbeddingFunction(client)
    chroma_client = chromadb.EphemeralClient()

    collection = chroma_client.get_or_create_collection(
        name="capstone_knowledge",
        embedding_function=embed_fn,
        metadata={"hnsw:space": "cosine"}
    )

    existing_ids = collection.get()["ids"]
    new_docs = [d for d in KNOWLEDGE_BASE if d["id"] not in existing_ids]

    if new_docs:
        collection.add(
            ids=[d["id"] for d in new_docs],
            documents=[d["text"] for d in new_docs],
            metadatas=[d["metadata"] for d in new_docs]
        )
        print(f"[KB] Added {len(new_docs)} documents to knowledge base.")

    return collection


def retrieve_context(query: str, collection: chromadb.Collection, n_results: int = 3) -> str:
    """Retrieve relevant context for a query from ChromaDB."""
    results = collection.query(query_texts=[query], n_results=n_results)
    docs = results["documents"][0]
    return "\n\n".join([f"Context {i+1}: {doc}" for i, doc in enumerate(docs)])


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 3: TOOLS (Unit 2 — at least 2 tools required)
# ═══════════════════════════════════════════════════════════════════════════════

def tool_one(input_text: str) -> str:
    """
    TODO: Implement your first tool.
    
    Example tools:
      - search_web(query) → returns web search results
      - get_stock_price(ticker) → returns current stock price
      - search_case_law(keyword) → returns legal case summaries
      - generate_quiz(topic) → returns quiz questions
    
    Args:
        input_text: The tool's input parameter
    Returns:
        str: The tool's output as a string
    """
    # TODO: Implement tool logic
    return f"TODO: tool_one result for input: {input_text}"


def tool_two(input_text: str) -> str:
    """
    TODO: Implement your second tool.
    
    Args:
        input_text: The tool's input parameter
    Returns:
        str: The tool's output as a string
    """
    # TODO: Implement tool logic
    return f"TODO: tool_two result for input: {input_text}"


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 4: LANGGRAPH WORKFLOW (Unit 3 — at least 3 nodes required)
# ═══════════════════════════════════════════════════════════════════════════════

class AgentState(TypedDict):
    """
    The shared state passed between all nodes in the graph.
    Add or remove fields based on your domain's needs.
    """
    user_query:    str               # The original user question
    query_type:    str               # Classification result: "rag", "tool", "general"
    retrieved_context: str           # Context retrieved from ChromaDB
    tool_output:   str               # Output from a tool call
    final_answer:  str               # The agent's final response


def classifier_node(state: AgentState) -> dict:
    """
    Node 1 (REQUIRED): Classify the user's query.
    Determines whether to use RAG, a tool, or general knowledge.
    
    TODO: Improve the routing logic for your domain.
    """
    query = state["user_query"].lower()

    # TODO: Customise these keywords for your domain
    if any(kw in query for kw in ["search", "find", "lookup", "what is", "explain"]):
        query_type = "rag"
    elif any(kw in query for kw in ["calculate", "compute", "score", "price"]):
        query_type = "tool"
    else:
        query_type = "general"

    print(f"[Classifier] Query type: {query_type}")
    return {"query_type": query_type}


def rag_node(state: AgentState) -> dict:
    """
    Node 2a: Retrieve relevant context from ChromaDB.
    Activated when query_type == "rag".
    """
    # This node needs access to the collection — passed via closure
    # TODO: Make sure your collection is accessible here
    context = f"TODO: Call retrieve_context(state['user_query'], collection) here"
    print(f"[RAG] Retrieved context for: {state['user_query'][:50]}...")
    return {"retrieved_context": context}


def tool_node(state: AgentState) -> dict:
    """
    Node 2b: Execute the appropriate tool.
    Activated when query_type == "tool".
    
    TODO: Add logic to choose between tool_one and tool_two.
    """
    # TODO: Choose and execute the right tool based on the query
    result = tool_one(state["user_query"])
    print(f"[Tool] Executed tool_one")
    return {"tool_output": result}


def generator_node(state: AgentState) -> dict:
    """
    Node 3 (REQUIRED): Generate the final answer using Gemini.
    Combines retrieved context and/or tool outputs with the user query.
    """
    # TODO: Replace this with your actual Gemini client call
    context = state.get("retrieved_context", "")
    tool_output = state.get("tool_output", "")

    context_section = ""
    if context:
        context_section = f"\n\nRelevant Knowledge:\n{context}"
    if tool_output:
        context_section += f"\n\nTool Result:\n{tool_output}"

    prompt = f"""You are {AGENT_NAME}, a helpful assistant for the {DOMAIN} domain.
{context_section}

User Question: {state['user_query']}

Provide a clear, helpful answer based on the information above."""

    # TODO: Call the Gemini API here
    # response = gemini_client.models.generate_content(model=GEMINI_MODEL, contents=prompt)
    # answer = response.text
    answer = f"TODO: Implement Gemini call in generator_node. Prompt ready:\n{prompt[:200]}..."

    print(f"[Generator] Answer generated ({len(answer)} chars)")
    return {"final_answer": answer}


def route_after_classifier(state: AgentState) -> str:
    """Conditional edge: routes to RAG node or Tool node based on query_type."""
    if state["query_type"] == "rag":
        return "rag"
    elif state["query_type"] == "tool":
        return "tool"
    else:
        return "generator"  # Skip retrieval for general queries


def build_agent_graph() -> StateGraph:
    """Assemble the LangGraph workflow."""
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("classifier", classifier_node)
    workflow.add_node("rag",        rag_node)
    workflow.add_node("tool",       tool_node)
    workflow.add_node("generator",  generator_node)

    # Set entry point
    workflow.set_entry_point("classifier")

    # Add conditional routing from classifier
    workflow.add_conditional_edges(
        "classifier",
        route_after_classifier,
        {
            "rag":       "rag",
            "tool":      "tool",
            "generator": "generator"
        }
    )

    # Both RAG and Tool nodes feed into the generator
    workflow.add_edge("rag",  "generator")
    workflow.add_edge("tool", "generator")
    workflow.add_edge("generator", END)

    return workflow.compile()


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 5: LLM-AS-JUDGE EVALUATION (Unit 4 — required)
# ═══════════════════════════════════════════════════════════════════════════════

# TODO: Replace these with domain-specific test questions and expected answers
TEST_CASES = [
    {
        "query":    "TODO: Test question 1",
        "expected": "TODO: What the answer should cover"
    },
    {
        "query":    "TODO: Test question 2",
        "expected": "TODO: What the answer should cover"
    },
    {
        "query":    "TODO: Test question 3",
        "expected": "TODO: What the answer should cover"
    },
    {
        "query":    "TODO: Test question 4",
        "expected": "TODO: What the answer should cover"
    },
    {
        "query":    "TODO: Test question 5",
        "expected": "TODO: What the answer should cover"
    },
]


def llm_judge(query: str, expected: str, actual: str, client: genai.Client) -> dict:
    """
    LLM-as-Judge: Uses Gemini to score an agent's response on a scale of 1-5.
    
    Returns:
        dict with keys: score (1-5), reasoning (str), passed (bool)
    """
    judge_prompt = f"""You are an impartial evaluator. Score the AI agent's response on a scale of 1 to 5.

SCORING RUBRIC:
  5 — Perfect: Correct, complete, and clearly explained
  4 — Good: Correct and mostly complete, minor gaps
  3 — Adequate: Partially correct or incomplete
  2 — Poor: Mostly incorrect or very incomplete
  1 — Fail: Completely wrong or irrelevant

USER QUESTION: {query}
EXPECTED COVERAGE: {expected}
AGENT RESPONSE: {actual}

Respond with ONLY a JSON object:
{{"score": <1-5>, "reasoning": "<one sentence>", "passed": <true if score >= 3>}}"""

    response = client.models.generate_content(model=GEMINI_MODEL, contents=judge_prompt)
    try:
        raw = response.text.strip().strip("```json").strip("```").strip()
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"score": 0, "reasoning": "Evaluation failed (parse error)", "passed": False}


def run_evaluation(agent_graph, client: genai.Client):
    """Run LLM-as-Judge evaluation on all test cases and print a report."""
    print("\n" + "=" * 60)
    print(f"  EVALUATION REPORT — {AGENT_NAME}")
    print("=" * 60)

    results = []
    for i, test in enumerate(TEST_CASES, 1):
        print(f"\n[Test {i}/{len(TEST_CASES)}] Query: {test['query']}")

        # Get agent's response
        state = agent_graph.invoke({"user_query": test["query"]})
        agent_answer = state.get("final_answer", "No answer generated.")

        # Judge the response
        judgment = llm_judge(test["query"], test["expected"], agent_answer, client)
        results.append({"test": i, **judgment})

        status = "✅ PASS" if judgment["passed"] else "❌ FAIL"
        print(f"  Agent Answer: {agent_answer[:100]}...")
        print(f"  Judge Score:  {judgment['score']}/5 — {judgment['reasoning']} {status}")

    # Summary
    avg_score  = sum(r["score"] for r in results) / len(results)
    pass_count = sum(1 for r in results if r["passed"])

    print(f"\n{'─' * 60}")
    print(f"  Average Score:  {avg_score:.1f} / 5.0")
    print(f"  Tests Passed:   {pass_count} / {len(TEST_CASES)}")
    print(f"  Overall Status: {'✅ PASS' if avg_score >= 3.0 else '❌ NEEDS IMPROVEMENT'}")
    print("=" * 60)


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN RUNNER
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    print("=" * 60)
    print(f"  Capstone: {AGENT_NAME}")
    print(f"  Domain:   {DOMAIN}")
    print("=" * 60)

    # Check API key
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("\n⚠️  Please set the GEMINI_API_KEY environment variable.")
        print("    export GEMINI_API_KEY='your-key-here'")
        return

    client = genai.Client(api_key=api_key)

    # Setup
    print("\n[1] Setting up knowledge base...")
    collection = setup_knowledge_base(client)
    print(f"    Documents loaded: {collection.count()}")

    # Build agent
    print("\n[2] Building LangGraph agent...")
    agent = build_agent_graph()
    print("    Graph compiled successfully.")

    # Interactive demo
    print("\n[3] Running sample queries...")
    sample_queries = [
        TEST_CASES[0]["query"] if TEST_CASES else "Hello, what can you help me with?",
        TEST_CASES[1]["query"] if len(TEST_CASES) > 1 else "Tell me more.",
    ]

    for query in sample_queries:
        print(f"\n🧑 User: {query}")
        result = agent.invoke({"user_query": query})
        print(f"🤖 Agent: {result.get('final_answer', 'No answer generated.')}")

    # Evaluation
    print("\n[4] Running LLM-as-Judge evaluation...")
    run_evaluation(agent, client)

    print("\n✅ Capstone demo complete!")
    print("   Next steps:")
    print("   1. Fill in all TODO sections")
    print("   2. Add 10+ domain documents to KNOWLEDGE_BASE")
    print("   3. Implement real tools")
    print("   4. Add FastAPI server (see unit-4/4_agent_deployment.py)")
    print("   5. Write report.md with evaluation results")


if __name__ == "__main__":
    main()
