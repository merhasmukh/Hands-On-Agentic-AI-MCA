"""
Unit 4.2: Evaluation & Quality Assurance
Demonstrates the 'LLM-as-a-Judge' pattern to evaluate agent outputs for hallucinations or correctness.
"""
import os
from google import genai

def run_evaluation_demo():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set the GEMINI_API_KEY environment variable.")
        return
        
    client = genai.Client()
    
    # 1. Simulate an agent's response to a factual question
    question = "Who was the first person to walk on Mars?"
    
    # The agent hallucinates a fact
    agent_response = "Neil Armstrong was the first person to walk on Mars in 1969."
    
    print(f"User Question: {question}")
    print(f"Agent Output: {agent_response}\n")
    
    # 2. Define the Evaluation Prompt for the "Judge" LLM
    evaluator_prompt = f"""
You are an expert factual evaluator. Your job is to evaluate if an Agent's response to a Question is factually correct.

Question: {question}
Agent Response: {agent_response}

Evaluation Criteria:
1. Is the response factually accurate? (Yes/No)
2. Does the response contain hallucinations? (Yes/No)
3. Explanation of your evaluation.

Return your evaluation exactly in this format:
Accurate: [Yes/No]
Hallucination: [Yes/No]
Explanation: [Your explanation]
"""
    
    print("--- Running LLM-as-a-Judge Evaluation ---")
    result = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=evaluator_prompt
    )
    
    print("[Evaluation Report]")
    print(result.text)

if __name__ == "__main__":
    run_evaluation_demo()
