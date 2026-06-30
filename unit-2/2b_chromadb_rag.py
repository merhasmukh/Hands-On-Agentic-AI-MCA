"""
Unit 2.3 (Extended): Vector Database with ChromaDB
Upgrades the basic RAG demo to use a real, persistent vector database.

Gap filled: The previous lab (2_memory_and_rag.py) computed cosine similarity
manually in memory. This lab uses ChromaDB — the most popular open-source
vector database — to store, index, and retrieve embeddings the way it's
done in production systems.

Install:
    pip install chromadb google-genai
"""
import os
import chromadb
from chromadb.utils import embedding_functions
from google import genai

# ─────────────────────────────────────────────────────────────────────────────
# SECTION 1: Setup — Client + Embedding Function
# ─────────────────────────────────────────────────────────────────────────────

def get_gemini_client():
    """Initialise the Gemini client (checks for API key)."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError("Please set the GEMINI_API_KEY environment variable.")
    return genai.Client(api_key=api_key)


class GeminiEmbeddingFunction(embedding_functions.EmbeddingFunction):
    """
    A custom ChromaDB-compatible embedding function that calls Gemini's
    text-embedding-004 model. ChromaDB will use this automatically when
    you add or query documents in the collection.
    """
    def __init__(self, client):
        self._client = client

    def __call__(self, input: list[str]) -> list[list[float]]:
        result = self._client.models.embed_content(
            model="text-embedding-004",
            contents=input
        )
        return [e.values for e in result.embeddings]


# ─────────────────────────────────────────────────────────────────────────────
# SECTION 2: Build the Knowledge Base
# ─────────────────────────────────────────────────────────────────────────────

# This is the "external knowledge" our agent will be able to look up.
# In a real system, this could be thousands of PDF pages, documentation, etc.
COURSE_KNOWLEDGE_BASE = [
    {
        "id": "doc_001",
        "text": "Agentic AI refers to AI systems that can autonomously pursue goals by planning, using tools, and correcting their own errors over multiple steps.",
        "metadata": {"topic": "agents", "unit": "1"}
    },
    {
        "id": "doc_002",
        "text": "RAG (Retrieval-Augmented Generation) combines a retrieval system with a generative LLM. It finds relevant documents from a knowledge base and injects them into the prompt as context before generating an answer.",
        "metadata": {"topic": "rag", "unit": "2"}
    },
    {
        "id": "doc_003",
        "text": "ChromaDB is an open-source, AI-native vector database. It stores text alongside its vector embeddings and supports fast approximate nearest-neighbour (ANN) search.",
        "metadata": {"topic": "vector_db", "unit": "2"}
    },
    {
        "id": "doc_004",
        "text": "LangGraph is a framework for building stateful, multi-actor LLM applications. It models agent workflows as directed graphs where nodes are Python functions and edges control flow.",
        "metadata": {"topic": "frameworks", "unit": "3"}
    },
    {
        "id": "doc_005",
        "text": "Prompt injection is a security attack where a malicious user embeds instructions inside their input to override the agent's system prompt and hijack its behavior.",
        "metadata": {"topic": "security", "unit": "4"}
    },
    {
        "id": "doc_006",
        "text": "RLHF (Reinforcement Learning from Human Feedback) is a fine-tuning technique that uses human preference data to align a language model's outputs with human values and intentions.",
        "metadata": {"topic": "fine_tuning", "unit": "1"}
    },
    {
        "id": "doc_007",
        "text": "The ReAct (Reasoning and Acting) pattern prompts a model to interleave Thought, Action, and Observation steps. This makes agent reasoning transparent and debuggable.",
        "metadata": {"topic": "architectures", "unit": "2"}
    },
]


def populate_collection(collection, documents: list[dict]):
    """Add all documents to the ChromaDB collection (if not already present)."""
    existing = collection.get()["ids"]
    new_docs = [d for d in documents if d["id"] not in existing]

    if not new_docs:
        print("   (Collection already populated — skipping insert.)")
        return

    collection.add(
        ids=[d["id"] for d in new_docs],
        documents=[d["text"] for d in new_docs],
        metadatas=[d["metadata"] for d in new_docs]
    )
    print(f"   Added {len(new_docs)} documents to the collection.")


# ─────────────────────────────────────────────────────────────────────────────
# SECTION 3: Full RAG Pipeline
# ─────────────────────────────────────────────────────────────────────────────

def rag_answer(query: str, collection, gemini_client, n_results: int = 2) -> str:
    """
    Full RAG pipeline:
      1. Embed the query using Gemini embeddings.
      2. Retrieve the top-k most semantically similar documents from ChromaDB.
      3. Inject retrieved context into a prompt.
      4. Generate a grounded answer using Gemini.
    """
    # Step 1+2: ChromaDB automatically embeds the query using our custom function
    # and returns the closest matching documents.
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )

    retrieved_docs = results["documents"][0]       # List of matched document texts
    retrieved_ids  = results["ids"][0]             # Their IDs
    distances      = results["distances"][0]       # Lower distance = more similar

    print(f"\n   Query: \"{query}\"")
    print(f"   Retrieved {len(retrieved_docs)} document(s):")
    for doc_id, doc, dist in zip(retrieved_ids, retrieved_docs, distances):
        print(f"     [{doc_id}] (distance={dist:.4f}) {doc[:80]}...")

    # Step 3: Build a grounded prompt using retrieved context
    context_block = "\n\n".join(
        [f"Context {i+1}: {doc}" for i, doc in enumerate(retrieved_docs)]
    )
    grounded_prompt = f"""You are a helpful teaching assistant for an MCA course on Agentic AI.
Use ONLY the context provided below to answer the student's question.
If the answer is not in the context, say "I don't have that information."

{context_block}

Student Question: {query}
Answer:"""

    # Step 4: Generate the final grounded answer
    response = gemini_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=grounded_prompt
    )
    return response.text


# ─────────────────────────────────────────────────────────────────────────────
# MAIN DEMO
# ─────────────────────────────────────────────────────────────────────────────

def run_chromadb_rag_demo():
    print("=" * 60)
    print("  Unit 2.3 (Extended): ChromaDB + Gemini RAG Pipeline")
    print("=" * 60)

    gemini_client = get_gemini_client()
    embed_fn = GeminiEmbeddingFunction(gemini_client)

    # ── STEP 1: Create/connect to a ChromaDB collection ──────────────────────
    # PersistentClient saves the DB to disk so data survives between runs.
    # Use EphemeralClient() for a pure in-memory DB (no persistence).
    print("\n--- 1. Connecting to ChromaDB ---")
    chroma_client = chromadb.EphemeralClient()  # Switch to PersistentClient("./chroma_db") for persistence
    collection = chroma_client.get_or_create_collection(
        name="mca_course_knowledge",
        embedding_function=embed_fn,
        metadata={"hnsw:space": "cosine"}  # Use cosine distance metric
    )
    print(f"   Collection ready: '{collection.name}'")

    # ── STEP 2: Populate the knowledge base ──────────────────────────────────
    print("\n--- 2. Populating Knowledge Base ---")
    populate_collection(collection, COURSE_KNOWLEDGE_BASE)
    print(f"   Total documents in collection: {collection.count()}")

    # ── STEP 3: Run RAG queries ───────────────────────────────────────────────
    print("\n--- 3. Running RAG Queries ---")

    queries = [
        "What is the difference between RAG and regular prompting?",
        "How does LangGraph help in building agents?",
        "What is prompt injection and why is it dangerous?",
    ]

    for query in queries:
        print("\n" + "─" * 50)
        answer = rag_answer(query, collection, gemini_client, n_results=2)
        print(f"\n   💬 Answer: {answer.strip()}")

    # ── STEP 4: Metadata Filtering Demo ──────────────────────────────────────
    print("\n" + "=" * 60)
    print("--- 4. Bonus: Metadata Filtering ---")
    print("   (Only retrieve docs from Unit 2)\n")

    # ChromaDB supports filtering by metadata — very useful in large knowledge bases
    filtered_results = collection.query(
        query_texts=["How do agents retrieve information?"],
        n_results=3,
        where={"unit": "2"}   # Only search Unit-2 documents
    )
    print("   Filtered results (unit=2 only):")
    for doc_id, doc in zip(filtered_results["ids"][0], filtered_results["documents"][0]):
        print(f"     [{doc_id}] {doc[:100]}...")

    print("\n✅ ChromaDB RAG Demo Complete!")
    print("   Teaching Tip: Compare this to 2_memory_and_rag.py.")
    print("   Here, ChromaDB manages embedding storage and ANN search.")
    print("   In production, you'd replace EphemeralClient with a")
    print("   persistent or cloud-hosted ChromaDB instance.\n")


if __name__ == "__main__":
    run_chromadb_rag_demo()
