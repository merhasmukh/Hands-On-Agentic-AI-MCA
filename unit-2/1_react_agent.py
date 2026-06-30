"""
Unit 2.1 & 2.2: Agent Architectures & Planning
A simple from-scratch implementation of the ReAct (Reasoning + Acting) loop.
"""
import os
from google import genai

def fake_search_tool(query):
    """A mock search engine."""
    if "capital of france" in query.lower():
        return "The capital of France is Paris."
    elif "population of paris" in query.lower():
        return "The population of Paris is approximately 2.1 million."
    else:
        return "Search results not found."

def run_react_loop(question):
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set GEMINI_API_KEY environment variable.")
        return

    client = genai.Client()
    
    system_prompt = """
You are an agent that can solve problems using the ReAct framework.
You have access to a tool called 'Search'. 
You should think step-by-step. Use the following format exactly:

Question: the input question
Thought: your internal reasoning about what to do next
Action: the action to take (must be EXACTLY in the format 'Search: <query>')

Once you have the final answer to the question, output:
Final Answer: the final answer to the original question.
"""

    prompt = f"{system_prompt}\n\nQuestion: {question}\nThought:"
    
    print(f"--- Starting ReAct Loop for: '{question}' ---\n")
    
    # We use a loop to allow the agent to take multiple steps
    for step in range(5): 
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        output = response.text
        print(f"[LLM Output - Step {step+1}]\n{output}")
        
        # Append LLM output to conversation history so it remembers its reasoning
        prompt += f" {output}" 
        
        if "Final Answer:" in output:
            print("\n>>> Agent successfully reached the final answer.")
            break
            
        if "Action: Search:" in output:
            # Simple string parsing to extract the query
            try:
                action_line = [line for line in output.split('\n') if "Action: Search:" in line][0]
                query = action_line.replace("Action: Search:", "").strip()
                
                # Execute the tool on behalf of the LLM
                print(f"\n[System executing tool 'Search' with query: '{query}']")
                observation = fake_search_tool(query)
                print(f"[Observation]\n{observation}\n")
                
                # Append observation to prompt for the next iteration
                prompt += f"\nObservation: {observation}\nThought:"
            except IndexError:
                print("Failed to parse action correctly.")
                break
    else:
        print("Agent failed to reach a conclusion within 5 steps.")
    
if __name__ == "__main__":
    # Example question that requires two steps of reasoning and searching
    run_react_loop("What is the population of the capital of France?")
