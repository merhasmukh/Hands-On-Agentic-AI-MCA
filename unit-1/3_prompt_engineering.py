"""
Unit 1.4: Prompt Engineering & Reasoning
Demonstrates Zero-Shot, Few-Shot, and Chain-of-Thought prompting strategies.
"""
import os
from google import genai

def prompt_engineering_examples():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set the GEMINI_API_KEY environment variable.")
        return
        
    client = genai.Client()
    model_id = 'gemini-2.5-flash'

    print("--- 1. Zero-Shot Prompting ---")
    # Asking the model to perform a task without providing examples
    zero_shot_prompt = "Classify the sentiment of this text: 'The new generative AI frameworks are incredibly powerful but somewhat complex to learn initially.'"
    print(f"Prompt: {zero_shot_prompt}")
    res_zero = client.models.generate_content(model=model_id, contents=zero_shot_prompt)
    print(f"Response: {res_zero.text}\n")


    print("--- 2. Few-Shot Prompting ---")
    # Providing examples to guide the model's output format and style
    few_shot_prompt = """
    Classify the topic of the news headlines.
    
    Headline: "Stock market reaches all time high"
    Topic: Finance
    
    Headline: "Local team wins championship game"
    Topic: Sports
    
    Headline: "New AI model released by tech giant"
    Topic: Technology
    
    Headline: "Senate passes new infrastructure bill"
    Topic:
    """
    print(f"Prompt:\n{few_shot_prompt.strip()}")
    res_few = client.models.generate_content(model=model_id, contents=few_shot_prompt)
    print(f"Response: {res_few.text.strip()}\n")


    print("\n--- 3. Chain-of-Thought (CoT) Prompting ---")
    # Asking the model to explain its reasoning step-by-step
    cot_prompt = """
    Solve the logic puzzle by explaining your reasoning step by step.
    
    Problem: A cafeteria has 23 apples. If they use 20 to make lunch and buy 6 more, how many apples do they have?
    """
    print(f"Prompt:\n{cot_prompt.strip()}")
    res_cot = client.models.generate_content(model=model_id, contents=cot_prompt)
    print(f"Response:\n{res_cot.text}\n")

if __name__ == "__main__":
    prompt_engineering_examples()
