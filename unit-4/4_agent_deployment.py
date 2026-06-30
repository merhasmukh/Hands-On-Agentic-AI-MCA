"""
Unit 4 (Extended): Deploying an AI Agent as a REST API with FastAPI

Gap filled: Students have built agents that run in a terminal. This lab shows
how to wrap an agent in a FastAPI web service — the standard way to deploy AI
agents for production use (web apps, mobile apps, enterprise integration).

Architecture:
  ┌──────────────┐   HTTP POST /chat   ┌──────────────────────────────────┐
  │ Any Client   │ ──────────────────► │  FastAPI Agent Server            │
  │ (curl, app,  │                     │  ┌────────────────────────────┐  │
  │  mobile)     │ ◄──────────────────  │  │ Gemini Agent (stateless)  │  │
  └──────────────┘   JSON Response      │  └────────────────────────────┘  │
                                        └──────────────────────────────────┘

Deployment Journey (shown in comments):
  Local Dev  →  Docker Container  →  Cloud Run / Kubernetes  →  Production

Install:
    pip install fastapi uvicorn google-genai

Run the server:
    uvicorn unit-4.4_agent_deployment:app --reload --port 8000

Test it:
    curl -X POST http://localhost:8000/chat \\
         -H "Content-Type: application/json" \\
         -d '{"message": "What is an AI agent?"}'
"""
import os
import time
from typing import Optional
from datetime import datetime

# ─────────────────────────────────────────────────────────────────────────────
# FastAPI App Setup
# ─────────────────────────────────────────────────────────────────────────────
try:
    from fastapi import FastAPI, HTTPException
    from fastapi.middleware.cors import CORSMiddleware
    from pydantic import BaseModel
    FASTAPI_AVAILABLE = True
except ImportError:
    FASTAPI_AVAILABLE = False

from google import genai


# ─────────────────────────────────────────────────────────────────────────────
# Data Models (Request & Response schemas)
# ─────────────────────────────────────────────────────────────────────────────

if FASTAPI_AVAILABLE:
    class ChatRequest(BaseModel):
        """Schema for incoming chat requests."""
        message: str
        session_id: Optional[str] = "default"
        max_tokens: Optional[int] = 500

    class ChatResponse(BaseModel):
        """Schema for outgoing chat responses."""
        reply: str
        session_id: str
        model: str
        latency_ms: int
        timestamp: str

    class HealthResponse(BaseModel):
        """Schema for health check endpoint."""
        status: str
        model: str
        api_key_set: bool
        timestamp: str


# ─────────────────────────────────────────────────────────────────────────────
# Agent Logic (core AI functionality, decoupled from FastAPI)
# ─────────────────────────────────────────────────────────────────────────────

# System prompt that defines the agent's persona
SYSTEM_PROMPT = """You are an expert AI teaching assistant for an MCA course on Agentic AI.
Your role is to help students understand concepts from the course syllabus.

Guidelines:
- Answer clearly and concisely (2-4 sentences unless a longer explanation is needed)
- When relevant, mention which Unit covers the topic (Unit 1-4)
- Use examples to clarify abstract concepts
- Encourage curiosity and experimentation
- If asked about something outside the course, gently redirect

Course units:
  Unit 1: Foundations of AI & Intelligent Agents
  Unit 2: Agent Architectures, Memory & Tool Use
  Unit 3: Multi-Agent Systems, Frameworks & Orchestration
  Unit 4: Agent Design, Evaluation & Responsible AI
"""

def get_agent_response(message: str, client: genai.Client) -> str:
    """
    Core agent logic — takes a user message and returns an AI response.
    This function is pure and independent of FastAPI (easier to test).
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=message,
        config={
            "system_instruction": SYSTEM_PROMPT,
            "max_output_tokens": 500,
            "temperature": 0.7,
        }
    )
    return response.text


# ─────────────────────────────────────────────────────────────────────────────
# FastAPI Application
# ─────────────────────────────────────────────────────────────────────────────

if FASTAPI_AVAILABLE:
    app = FastAPI(
        title="MCA Agentic AI — Course Assistant API",
        description="A FastAPI-powered AI agent for MCA Sem-3 Agentic AI course queries.",
        version="1.0.0",
        docs_url="/docs",      # Swagger UI at http://localhost:8000/docs
        redoc_url="/redoc"     # ReDoc UI at http://localhost:8000/redoc
    )

    # Enable CORS — allows a web frontend (React, Vue, etc.) to call this API
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],    # In production: specify your frontend domain
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Initialise the Gemini client once at startup (not on every request)
    _gemini_client: Optional[genai.Client] = None

    def get_client() -> genai.Client:
        """Lazy-initialise the Gemini client (singleton pattern)."""
        global _gemini_client
        if _gemini_client is None:
            api_key = os.environ.get("GEMINI_API_KEY")
            if not api_key:
                raise HTTPException(
                    status_code=503,
                    detail="GEMINI_API_KEY environment variable not set. Server is not ready."
                )
            _gemini_client = genai.Client(api_key=api_key)
        return _gemini_client


    # ── Endpoints ─────────────────────────────────────────────────────────────

    @app.get("/", summary="Root", tags=["Info"])
    def root():
        """Welcome endpoint with links to documentation."""
        return {
            "message": "MCA Agentic AI Course Assistant API",
            "docs": "/docs",
            "health": "/health",
            "chat": "POST /chat"
        }

    @app.get("/health", response_model=HealthResponse, summary="Health Check", tags=["Ops"])
    def health_check():
        """
        Health check endpoint — used by load balancers and monitoring systems.
        Returns the server status, model name, and whether the API key is configured.
        """
        return HealthResponse(
            status="healthy",
            model="gemini-2.5-flash",
            api_key_set=bool(os.environ.get("GEMINI_API_KEY")),
            timestamp=datetime.utcnow().isoformat()
        )

    @app.post("/chat", response_model=ChatResponse, summary="Chat with Agent", tags=["Agent"])
    def chat(request: ChatRequest):
        """
        Main chat endpoint. Send a message, receive an AI response.

        - **message**: Your question or message to the agent
        - **session_id**: Optional identifier to group related requests (for logging)
        - **max_tokens**: Optional maximum response length

        Example request body:
        ```json
        {
          "message": "Explain the ReAct pattern in simple terms.",
          "session_id": "student-42"
        }
        ```
        """
        if not request.message.strip():
            raise HTTPException(status_code=400, detail="Message cannot be empty.")

        client = get_client()

        # Track latency
        start_time = time.time()
        try:
            reply = get_agent_response(request.message, client)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")
        latency_ms = int((time.time() - start_time) * 1000)

        return ChatResponse(
            reply=reply,
            session_id=request.session_id or "default",
            model="gemini-2.5-flash",
            latency_ms=latency_ms,
            timestamp=datetime.utcnow().isoformat()
        )

    @app.get("/models", summary="List Available Models", tags=["Info"])
    def list_models():
        """Returns the list of models this server can use."""
        return {
            "available_models": [
                {"name": "gemini-2.5-flash", "description": "Default — fast, efficient"},
                {"name": "gemini-2.5-pro",   "description": "More capable, higher cost"},
            ],
            "current_model": "gemini-2.5-flash"
        }


# ─────────────────────────────────────────────────────────────────────────────
# Standalone test (no server needed)
# ─────────────────────────────────────────────────────────────────────────────

def demo_without_server():
    """Test the core agent logic without starting a server."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Please set the GEMINI_API_KEY environment variable.")
        return

    client = genai.Client(api_key=api_key)

    test_messages = [
        "What is the ReAct pattern?",
        "How is ChromaDB different from a regular database?",
        "Give me one exam tip for Unit 4.",
    ]

    print("Testing agent logic (no server required):\n")
    for msg in test_messages:
        print(f"📨 User: {msg}")
        start = time.time()
        reply = get_agent_response(msg, client)
        elapsed = int((time.time() - start) * 1000)
        print(f"🤖 Agent ({elapsed}ms): {reply.strip()}\n")
        print("─" * 60)


# ─────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import sys

    if "--server" in sys.argv:
        if not FASTAPI_AVAILABLE:
            print("Install FastAPI and uvicorn first:")
            print("  pip install fastapi uvicorn")
            sys.exit(1)

        import uvicorn
        print("=" * 60)
        print("  Unit 4: Agent Deployment — FastAPI Server Starting")
        print("=" * 60)
        print("\n  Endpoints available at:")
        print("    🌐 http://localhost:8000/       → Root")
        print("    📋 http://localhost:8000/docs   → Swagger UI (interactive)")
        print("    ❤️  http://localhost:8000/health → Health Check")
        print("    💬 http://localhost:8000/chat   → Chat (POST)")
        print()
        print("  Test with curl:")
        print('    curl -X POST http://localhost:8000/chat \\')
        print('         -H "Content-Type: application/json" \\')
        print('         -d \'{"message": "What is an AI agent?"}\'\n')
        uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)

    else:
        print("=" * 60)
        print("  Unit 4 (Extended): Agent Deployment Lab")
        print("=" * 60)
        print("""
DEPLOYMENT JOURNEY:
  1. LOCAL:      python 4_agent_deployment.py --server
  2. DOCKER:     docker build -t mca-agent . && docker run -p 8000:8000 mca-agent
  3. CLOUD RUN:  gcloud run deploy mca-agent --source . --region us-central1
  4. PRODUCTION: Add auth, rate limiting, logging, and monitoring
        """)
        demo_without_server()
        print("\n✅ Deployment Lab Complete!")
        print("   Run with --server flag to start the full FastAPI server.")
        print("   Visit http://localhost:8000/docs for the interactive API explorer.\n")
