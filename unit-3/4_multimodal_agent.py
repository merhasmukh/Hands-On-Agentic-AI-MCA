"""
Unit 3.4: Multimodal & Domain Agents
Demonstrates using a vision-language model to process images alongside text.
"""
import os
import requests
from io import BytesIO
from PIL import Image
from google import genai

def run_multimodal_demo():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set the GEMINI_API_KEY environment variable.")
        return
        
    client = genai.Client()
    
    print("--- 1. Fetching an Image ---")
    # Fetch a sample image of scones from a public URL
    image_url = "https://storage.googleapis.com/generativeai-downloads/images/scones.jpg"
    print(f"Downloading image from {image_url}...")
    response = requests.get(image_url)
    image = Image.open(BytesIO(response.content))
    
    print("\n--- 2. Querying the Multimodal Model ---")
    prompt = "What do you see in this image? Provide a bulleted list of items and their colors."
    print(f"Prompt: {prompt}")
    
    # Gemini natively supports multimodal inputs by passing a list containing text and image objects
    result = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[image, prompt]
    )
    
    print("\n[Model Output]")
    print(result.text)

if __name__ == "__main__":
    run_multimodal_demo()
