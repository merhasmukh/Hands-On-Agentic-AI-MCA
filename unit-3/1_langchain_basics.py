"""
Unit 3.2: Agent Development Frameworks (LangChain)
Demonstrates the basic building blocks of LangChain: Prompts, Models, and Output Parsers.
"""
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def run_langchain_basics():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set the GEMINI_API_KEY environment variable.")
        return

    # 1. Initialize the Model
    # Temperature controls creativity (0.0 = deterministic, 1.0 = creative)
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

    # 2. Create a Prompt Template
    # We define the system persona and the user input format
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert technical writer. Explain complex concepts in simple terms."),
        ("user", "Explain {concept} in one short paragraph.")
    ])

    # 3. Initialize an Output Parser
    # This extracts just the string text from the complex AIMessage object returned by the model
    output_parser = StrOutputParser()

    # 4. Build the Chain using LCEL (LangChain Expression Language)
    print("--- 1. Building the Chain ---")
    # The pipe '|' operator connects the output of one component to the input of the next
    chain = prompt | llm | output_parser
    
    print("Chain constructed: Prompt -> LLM -> OutputParser\n")

    # 5. Execute the Chain
    concept = "Directed Acyclic Graphs (DAGs)"
    print(f"--- 2. Executing Chain for concept: '{concept}' ---")
    
    # We pass the variables defined in the prompt template
    response = chain.invoke({"concept": concept})
    print(f"\nResult:\n{response}")

if __name__ == "__main__":
    run_langchain_basics()
