# Unit 1: Foundations of AI & Intelligent Agents - Hands-On

This directory contains Python scripts designed for instructors to demonstrate core concepts of Unit 1, and for students to experiment with. 

## Prerequisites
To run all Unit 1 scripts, install the `google-genai` package and set up an API key.

```bash
pip install google-genai
export GEMINI_API_KEY="your-gemini-api-key"
```
*(Note for instructors: You can use OpenAI or Anthropic SDKs similarly. We chose Gemini here as a readily accessible, modern framework.)*

## File Overview

### `1_intelligent_agents.py`
**Covers:** 1.2 Intelligent Agents: Concepts & Types
- **What it does:** Demonstrates the difference between a **Simple Reflex Agent** (a thermostat that reacts only to current temperature) and a **Model-Based Agent** (a sprinkler system that remembers past weather states).
- **Teaching tip:** Ask students to modify the Simple Reflex agent into a Goal-Based agent by adding a dynamic target and planning mechanism.

### `2_llm_basics.py`
**Covers:** 1.3 Large Language Models
- **What it does:** Shows how to initialize an LLM client, send a basic prompt, and manipulate parameters like `temperature` and `system_instruction` to change the persona of the model.
- **Teaching tip:** Run this live and show how changing the temperature from 0.0 to 1.5 affects the randomness of the "pirate" response.

### `3_prompt_engineering.py`
**Covers:** 1.4 Prompt Engineering & Reasoning
- **What it does:** Provides concrete examples of **Zero-shot**, **Few-shot**, and **Chain-of-Thought** prompting strategies.
- **Teaching tip:** For the Chain-of-Thought example, show how complex logic puzzles fail with standard prompting but succeed when you append "Think step by step."

### `4_fine_tuning.py`
**Covers:** 1.3 Large Language Models — Fine-Tuning
- **What it does:** Explains **LoRA (Low-Rank Adaptation)** intuition, then demonstrates the full Gemini fine-tuning API workflow: preparing training data, submitting a tuning job, monitoring progress, and comparing the base model vs. the fine-tuned model side by side.
- **Default mode:** Runs in **simulation mode** (no API call, no cost) so students can understand the workflow. Set `actually_tune=True` to submit a real job.
- **Teaching tip:** Emphasise *when* to fine-tune vs. prompt engineer (use the table in the file header). Fine-tuning is not always better — it's a trade-off between cost and consistency.

## Instructions for Students
1. Review the code in each file to understand the logic and API usage.
2. Run the scripts using your terminal, for example: `python 1_intelligent_agents.py`
3. Modify the prompts, parameters, and agent code to observe how the behavior of the agents and models change.
4. For `4_fine_tuning.py`, first run in simulation mode, then (with instructor guidance) try a real tuning job using `actually_tune=True`.
