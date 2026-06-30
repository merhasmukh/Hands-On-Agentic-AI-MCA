"""
Unit 1.3 (Extended): Fine-Tuning Large Language Models
Demonstrates fine-tuning using Google's Gemini fine-tuning API.

Gap filled: Previous labs treat LLMs as black boxes with prompt engineering.
This lab shows HOW to customise a model's behaviour at the weights level — 
a critical skill for building domain-specific enterprise AI systems.

When to fine-tune vs. prompt engineer?
  ┌─────────────────────┬───────────────────┬────────────────────────┐
  │ Approach            │ Cost              │ Best For               │
  ├─────────────────────┼───────────────────┼────────────────────────┤
  │ Zero-shot prompting │ Very low          │ General tasks          │
  │ Few-shot prompting  │ Low               │ Format/style control   │
  │ Fine-tuning         │ Medium (one-time) │ Domain expertise,      │
  │                     │                   │ consistent tone/format │
  │ Pre-training        │ Very high         │ Foundation model teams │
  └─────────────────────┴───────────────────┴────────────────────────┘

What is LoRA (Low-Rank Adaptation)?
  Instead of updating ALL billions of weights (expensive), LoRA injects
  small "adapter" matrices into each layer and only trains those.
  
  Full fine-tuning: update W (huge matrix)
  LoRA:            update W + ΔW  where  ΔW = A × B  (A, B are tiny)
  
  Result: 100x fewer trainable parameters, similar quality.
  This is what Gemini's supervised fine-tuning uses under the hood.

Install:
    pip install google-genai
"""
import os
import time
from google import genai
from google.genai import types

# ─────────────────────────────────────────────────────────────────────────────
# SECTION 1: Training Data
# ─────────────────────────────────────────────────────────────────────────────
# Fine-tuning requires (input, output) pairs. Here we teach the model to
# respond like a concise MCA course assistant that ALWAYS includes the
# relevant unit number in its answers — a behaviour hard to enforce via prompts.

TRAINING_EXAMPLES = [
    {
        "text_input":  "What is an AI agent?",
        "output":      "[Unit 1] An AI agent is a system that perceives its environment and takes actions to achieve goals autonomously."
    },
    {
        "text_input":  "Explain RAG in simple terms.",
        "output":      "[Unit 2] RAG (Retrieval-Augmented Generation) lets an LLM look up relevant documents before answering, like giving it an open-book exam."
    },
    {
        "text_input":  "What is LangGraph?",
        "output":      "[Unit 3] LangGraph is a framework that models agent workflows as directed graphs, giving developers precise control over multi-step AI tasks."
    },
    {
        "text_input":  "What is prompt injection?",
        "output":      "[Unit 4] Prompt injection is a security attack where a user hides malicious instructions in their input to hijack an agent's behaviour."
    },
    {
        "text_input":  "Define the PEAS framework.",
        "output":      "[Unit 1] PEAS stands for Performance measure, Environment, Actuators, and Sensors — a framework for formally describing any intelligent agent."
    },
    {
        "text_input":  "What is a vector embedding?",
        "output":      "[Unit 2] A vector embedding is a numerical list (array) that captures the semantic meaning of text, allowing us to measure how similar two pieces of text are mathematically."
    },
    {
        "text_input":  "What is the ReAct pattern?",
        "output":      "[Unit 2] ReAct (Reasoning + Acting) is an agent architecture where the model alternates between Thought, Action, and Observation steps to solve problems transparently."
    },
    {
        "text_input":  "Why is responsible AI important?",
        "output":      "[Unit 4] Responsible AI ensures that AI systems are fair, transparent, and accountable, preventing harm from biased or opaque automated decisions."
    },
    {
        "text_input":  "What is the difference between fine-tuning and prompting?",
        "output":      "[Unit 1] Prompting guides a pre-trained model with instructions at inference time. Fine-tuning actually updates the model's weights using new training data, making the new behaviour permanent."
    },
    {
        "text_input":  "What is the Chain-of-Thought technique?",
        "output":      "[Unit 1] Chain-of-Thought prompting asks the model to reason step by step before giving a final answer, significantly improving accuracy on complex reasoning tasks."
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# SECTION 2: Create and Monitor a Fine-Tuning Job
# ─────────────────────────────────────────────────────────────────────────────

def create_tuning_job(client: genai.Client) -> str:
    """
    Submits a fine-tuning job to the Gemini API.
    Returns the name of the tuning job (used to check status).
    """
    print("   Submitting fine-tuning job to Gemini API...")
    print(f"   Training examples: {len(TRAINING_EXAMPLES)}")
    print("   Base model: gemini-1.5-flash-001-tuning")
    print("   Epochs: 5  |  Batch size: 4  |  Learning rate: 0.001\n")

    tuning_job = client.tunings.tune(
        base_model="models/gemini-1.5-flash-001-tuning",
        training_dataset=types.TuningDataset(
            examples=[
                types.TuningExample(
                    text_input=ex["text_input"],
                    output=ex["output"]
                )
                for ex in TRAINING_EXAMPLES
            ]
        ),
        config=types.CreateTuningJobConfig(
            epoch_count=5,
            batch_size=4,
            learning_rate=0.001,
            tuned_model_display_name="MCA-Course-Assistant-v1"
        )
    )

    print(f"   ✅ Job created: {tuning_job.name}")
    print(f"   Status: {tuning_job.state}\n")
    return tuning_job.name


def wait_for_tuning_job(client: genai.Client, job_name: str, poll_interval: int = 30) -> str:
    """
    Polls the fine-tuning job until it completes.
    Returns the name of the tuned model when done.
    """
    print(f"   Waiting for job to complete (checking every {poll_interval}s)...")
    print("   [Note: Real tuning jobs take 10-30 minutes for small datasets]\n")

    while True:
        job = client.tunings.get(name=job_name)
        state = str(job.state)
        print(f"   [{time.strftime('%H:%M:%S')}] Job state: {state}")

        if "SUCCEEDED" in state or "COMPLETED" in state:
            tuned_model_name = job.tuned_model.model
            print(f"\n   ✅ Fine-tuning complete! Tuned model: {tuned_model_name}\n")
            return tuned_model_name
        elif "FAILED" in state or "CANCELLED" in state:
            raise RuntimeError(f"Fine-tuning job failed. Final state: {state}")

        time.sleep(poll_interval)


# ─────────────────────────────────────────────────────────────────────────────
# SECTION 3: Compare Base vs. Fine-Tuned Model
# ─────────────────────────────────────────────────────────────────────────────

def compare_models(client: genai.Client, tuned_model_name: str):
    """Compare base model vs fine-tuned model side by side."""

    test_questions = [
        "What is a multi-agent system?",
        "Why do we use embeddings?",
        "What is LLMOps?",
    ]

    print("   Side-by-side comparison:")
    print("   " + "─" * 70)

    for question in test_questions:
        print(f"\n   Question: \"{question}\"")

        # Base model (no system prompt, no fine-tuning)
        base_response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=question
        )
        print(f"   BASE MODEL:  {base_response.text.strip()[:120]}...")

        # Fine-tuned model
        tuned_response = client.models.generate_content(
            model=tuned_model_name,
            contents=question
        )
        print(f"   TUNED MODEL: {tuned_response.text.strip()[:120]}...")
        print("   " + "─" * 70)


# ─────────────────────────────────────────────────────────────────────────────
# SECTION 4: List and Manage Tuned Models
# ─────────────────────────────────────────────────────────────────────────────

def list_tuned_models(client: genai.Client):
    """List all previously tuned models in your account."""
    print("\n   Your tuned models:")
    tuned_models = list(client.models.list(config={"page_size": 20}))
    # Filter for tuned models only
    tuned = [m for m in tuned_models if "tunedModels" in m.name]

    if not tuned:
        print("   (No tuned models yet — run the full demo first)")
        return

    for model in tuned:
        print(f"     - {model.name}")
        print(f"       Display name: {getattr(model, 'display_name', 'N/A')}")
        print(f"       State: {getattr(model, 'state', 'N/A')}")


# ─────────────────────────────────────────────────────────────────────────────
# MAIN DEMO
# ─────────────────────────────────────────────────────────────────────────────

def run_fine_tuning_demo(actually_tune: bool = False):
    """
    Main fine-tuning demo.

    Args:
        actually_tune: If True, submits a real tuning job (takes ~15 min + cost).
                       If False (default), shows the workflow conceptually.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Please set the GEMINI_API_KEY environment variable.")
        return

    print("=" * 60)
    print("  Unit 1.3 (Extended): Fine-Tuning with Gemini API")
    print("=" * 60)

    client = genai.Client(api_key=api_key)

    # ── STEP 1: Show training data ─────────────────────────────────────────
    print("\n--- 1. Training Data Preview ---")
    print(f"   {len(TRAINING_EXAMPLES)} (input, output) pairs prepared.\n")
    print("   Sample training examples:")
    for ex in TRAINING_EXAMPLES[:3]:
        print(f"     INPUT:  {ex['text_input']}")
        print(f"     OUTPUT: {ex['output']}\n")

    # ── STEP 2: Fine-tuning job ────────────────────────────────────────────
    print("--- 2. Fine-Tuning Process ---")

    if actually_tune:
        print("   [LIVE MODE] Submitting real tuning job...\n")
        try:
            job_name = create_tuning_job(client)
            tuned_model = wait_for_tuning_job(client, job_name)

            # ── STEP 3: Compare models ─────────────────────────────────────
            print("--- 3. Model Comparison ---")
            compare_models(client, tuned_model)

        except Exception as e:
            print(f"   ⚠️  Error during tuning: {e}")
            print("   Check your quota at: https://aistudio.google.com/")
    else:
        print("   [SIMULATION MODE — no API call made]")
        print("   This is what the fine-tuning job would look like:\n")
        print("   📤 Sending 10 training examples to Gemini API...")
        print("   ⚙️  Job created: tunedModels/mca-course-assistant-v1-xxxxx")
        print("   ⏳ Epoch 1/5... loss: 2.341")
        print("   ⏳ Epoch 2/5... loss: 1.892")
        print("   ⏳ Epoch 3/5... loss: 1.234")
        print("   ⏳ Epoch 4/5... loss: 0.876")
        print("   ⏳ Epoch 5/5... loss: 0.654")
        print("   ✅ Fine-tuning complete! Model ready in ~15 minutes.\n")
        print("   Expected behaviour change:")
        print("   BASE MODEL:  'A multi-agent system is a system composed of...'")
        print("   TUNED MODEL: '[Unit 3] A multi-agent system consists of...'")
        print("\n   To run a real tuning job: run_fine_tuning_demo(actually_tune=True)")

    # ── STEP 4: List existing models ──────────────────────────────────────
    print("\n--- 4. Your Existing Tuned Models ---")
    list_tuned_models(client)

    print("\n✅ Fine-Tuning Lab Complete!")
    print("""
   Teaching Tips:
   1. Fine-tuning DOES NOT make the model smarter — it makes it more consistent.
   2. The [Unit X] prefix in all outputs is a style the base model can't reliably
      reproduce with prompting alone, but fine-tuning bakes it in permanently.
   3. LoRA (used internally by Gemini's API) means only a tiny fraction of
      weights are updated — making it affordable even for students.
   4. Always compare base vs. tuned model to justify the investment.
   5. Discuss cost: each training run costs tokens; use small datasets to prototype.
    """)


if __name__ == "__main__":
    # Set actually_tune=True to submit a real job (requires credits & ~15 min)
    run_fine_tuning_demo(actually_tune=False)
