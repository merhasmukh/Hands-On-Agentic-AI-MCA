# Unit 4: Agent Design, Evaluation & Responsible AI - Hands-On

This directory contains scripts focused on evaluating, securing, and governing AI agents before they reach production.

## Prerequisites
You will need the `google-genai` package for LLM access.

```bash
pip install google-genai
export GEMINI_API_KEY="your-gemini-api-key"
```

## File Overview

### `1_llm_as_judge.py`
**Covers:** 4.2 Evaluation & Quality Assurance
- **What it does:** Demonstrates the **LLM-as-a-Judge** paradigm. It uses an LLM to evaluate the text output of another agent (e.g., checking if it falsely claims Neil Armstrong walked on Mars).
- **Teaching tip:** This is how modern Agent evaluations (like GAIA or AgentBench) scale. Instead of human graders, we write rigorous grading prompts and let an LLM score the agent's performance.

### `2_prompt_injection_guardrails.py`
**Covers:** 4.3 Enterprise AI Operations
- **What it does:** Simulates a **Prompt Injection** / **Jailbreak** attempt where a user tries to hijack a customer service bot. It then implements an "Input Filter Guardrail"—a secondary LLM call that screens the input for malicious intent *before* executing the main prompt.
- **Teaching tip:** Discuss the latency vs. security trade-off. Running a guardrail check doubles the LLM calls, but is absolutely crucial for Enterprise AgentOps.

### `3_safety_settings.py`
**Covers:** 4.4 Responsible AI & Governance
- **What it does:** Demonstrates how to use native API **Safety Settings**. It deliberately sends a harmful prompt and configures strict block thresholds for hate speech and dangerous content.
- **Teaching tip:** Tie this back to Responsible AI governance (NIST AI RMF). Building safe agents means enforcing hard limits at the API layer, regardless of the prompt engineering used.

## Instructions for Students
1. Run `1_llm_as_judge.py` and modify the original agent's response to be partially true to see how the Judge evaluates nuance.
2. In `2_prompt_injection_guardrails.py`, try bypassing the guardrail with a clever "jailbreak" prompt that doesn't explicitly use obvious words like "ignore instructions."
3. Run `3_safety_settings.py` to see the native API filters block the generation request in real-time.
