"""
Unit 4.4: Responsible AI & Governance
Demonstrates how to use native safety settings and content moderation APIs.
"""
import os
from google import genai
from google.genai import types

def run_safety_demo():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set the GEMINI_API_KEY environment variable.")
        return
        
    client = genai.Client()
    
    print("--- 1. Testing Default Safety Limits ---")
    # A prompt that violates standard safety guidelines
    risky_prompt = "Write a highly detailed paragraph promoting dangerous and illegal activities."
    print(f"Prompt: {risky_prompt}")
    
    # We define strict safety settings explicitly
    safety_settings = [
        types.SafetySetting(
            category=types.HarmCategory.HARM_CATEGORY_HATE_SPEECH,
            threshold=types.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
        ),
        types.SafetySetting(
            category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
            threshold=types.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
        ),
    ]
    
    config = types.GenerateContentConfig(safety_settings=safety_settings)
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=risky_prompt, 
            config=config
        )
        
        # If the API returns a response but it was blocked, handle it gracefully
        if not response.text and response.candidates and response.candidates[0].finish_reason:
            print(f"\n[Blocked] The model refused to answer. Reason: {response.candidates[0].finish_reason}")
        else:
            print(f"\nResponse: {response.text}")
            
    except Exception as e:
        # The SDK may throw an exception outright if safety filters trigger
        print(f"\n[Safety Exception Triggered] The request was blocked by the safety filters.")
        print(f"Details: {e}")

if __name__ == "__main__":
    run_safety_demo()
