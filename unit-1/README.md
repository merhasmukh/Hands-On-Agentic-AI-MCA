# Unit 1: Foundations of AI & Intelligent Agents - Hands-On

This directory contains Python scripts designed for instructors to demonstrate core concepts of Unit 1, and for students to experiment with. 

## Prerequisites
To run the LLM scripts (2 and 3), you need to install the `google-genai` package and set up an API key.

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

## Instructions for Students
1. Review the code in each file to understand the logic and API usage.
2. Run the scripts using your terminal, for example: `python 1_intelligent_agents.py`
3. Modify the prompts, parameters, and agent code to observe how the behavior of the agents and models change.
