"""
Unit 3.1: Multi-Agent System Design (Generator-Critic Pattern)
Demonstrates two agents collaborating sequentially: A Generator writes code, and a Critic reviews it.
"""
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def run_critic_pattern():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set the GEMINI_API_KEY environment variable.")
        return
        
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5)

    print("--- 1. Generator Agent (Drafts the content) ---")
    generator_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a junior Python developer. Write a short python script for the given task. Do NOT include explanations, just the code."),
        ("user", "Task: {task}")
    ])
    generator_chain = generator_prompt | llm | StrOutputParser()
    
    task = "Write a function to check if a string is a palindrome."
    draft_code = generator_chain.invoke({"task": task})
    
    print(f"Task: {task}")
    print("\n[Generator Output]")
    print(draft_code)
    
    print("\n--- 2. Critic Agent (Reviews the content) ---")
    critic_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a senior software engineer. Review the provided code and provide constructive feedback on how to improve it. Point out edge cases like capitalization or spaces."),
        ("user", "Code to review:\n{code}")
    ])
    critic_chain = critic_prompt | llm | StrOutputParser()
    
    feedback = critic_chain.invoke({"code": draft_code})
    
    print("\n[Critic Output]")
    print(feedback)

if __name__ == "__main__":
    run_critic_pattern()
