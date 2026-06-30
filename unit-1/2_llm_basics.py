"""
Unit 1.3: Large Language Models - Basics
This script demonstrates how to interact with an LLM (using the google-genai SDK).
Students learn about making API calls, setting parameters, and understanding context.

Prerequisites:
pip install google-genai
Set GEMINI_API_KEY in your environment variables.
"""

import os
from google import genai
from google.genai import types

def run_basic_llm_call():
    # Make sure API key is set
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set the GEMINI_API_KEY environment variable.")
        print("Example (mac/linux): export GEMINI_API_KEY='your_api_key'")
        print("Example (windows): set GEMINI_API_KEY=your_api_key")
        return

    # Initialize the client
    client = genai.Client()
    model_id = 'gemini-2.5-flash'

    print("--- 1. Basic Text Generation ---")
    prompt = "Explain the difference between an AI model and an AI agent in one sentence."
    print(f"Prompt: {prompt}")
    
    response = client.models.generate_content(
        model=model_id,
        contents=prompt,
    )
    print(f"\nResponse: {response.text}\n")
    
    print("--- 2. Generation with Parameters (Temperature & System Instructions) ---")
    # Setting a system instruction alters the model's persona
    config = types.GenerateContentConfig(
        system_instruction="You are a 19th-century pirate.",
        temperature=0.9, # Higher temperature = more creative/random
    )
    
    response_pirate = client.models.generate_content(
        model=model_id,
        contents="What is Artificial Intelligence?",
        config=config
    )
    print(f"Response: {response_pirate.text}\n")

if __name__ == "__main__":
    run_basic_llm_call()
