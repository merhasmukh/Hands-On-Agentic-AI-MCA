"""
Unit 2.4: Tool Use & Function Calling
Demonstrates how to provide external tools (functions) to an LLM so it can interact with the outside world.
"""
import os
from google import genai
from google.genai import types

# 1. Define the tool (A standard Python function with Type Hints and Docstrings)
# The LLM will read the docstring and parameter types to understand how to use this.
def get_current_weather(location: str) -> str:
    """Returns the current weather in a given location."""
    # In a real application, this would make an HTTP request to a weather REST API
    mock_weather_data = {
        "London": "Rainy, 12°C",
        "Tokyo": "Sunny, 22°C",
        "New York": "Cloudy, 15°C"
    }
    return mock_weather_data.get(location, "Weather data not available for this location.")

def run_tool_calling_demo():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set GEMINI_API_KEY environment variable.")
        return

    client = genai.Client()

    # 2. Tell the model about the tool
    # We pass the python function directly to the tools list
    tools = [get_current_weather]

    print("--- User Request ---")
    prompt = "Should I pack an umbrella for my trip to London today?"
    print(f"Prompt: {prompt}\n")

    print("--- 1. Initial LLM Call (LLM decides to use tool) ---")
    # We use a chat session to maintain conversation history during the tool call back-and-forth
    chat = client.chats.create(
        model="gemini-2.5-flash", 
        config=types.GenerateContentConfig(tools=tools)
    )
    
    response = chat.send_message(prompt)
    
    # Check if the model asked to call a function instead of providing text
    if response.function_calls:
        for function_call in response.function_calls:
            print(f"Model requested tool: '{function_call.name}'")
            print(f"Arguments provided by Model: {function_call.args}")
            
            # 3. Execute the tool locally on our system
            if function_call.name == "get_current_weather":
                # Extract the argument the LLM provided
                location_arg = function_call.args["location"]
                tool_result = get_current_weather(location_arg)
                
                print(f"\n[System executed tool -> Result: {tool_result}]")
                
                # 4. Send the result back to the model
                print("\n--- 2. Sending tool result back to LLM ---")
                
                # We package the result as a function response and send it back to the chat
                final_response = chat.send_message(
                    types.Part.from_function_response(
                        name=function_call.name,
                        response={"result": tool_result}
                    )
                )
                print(f"Final Answer from LLM: {final_response.text}")
    else:
        print(f"Model answered directly without tools: {response.text}")

if __name__ == "__main__":
    run_tool_calling_demo()
