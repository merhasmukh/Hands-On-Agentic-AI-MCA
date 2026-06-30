"""
Unit 2.3: Memory & Knowledge Retrieval (RAG)
Demonstrates basic text chunking, embedding generation, and semantic retrieval.
"""
import os
import math
from google import genai

def cosine_similarity(v1, v2):
    """Calculates the semantic similarity between two vectors."""
    dot_product = sum(a*b for a, b in zip(v1, v2))
    magnitude = math.sqrt(sum(a*a for a in v1)) * math.sqrt(sum(b*b for b in v2))
    if magnitude == 0:
        return 0
    return dot_product / magnitude

def run_rag_demo():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Please set GEMINI_API_KEY environment variable.")
        return

    client = genai.Client()
    
    # 1. Document to index (This represents our external "Memory" or Database)
    document = """
    Agentic AI refers to artificial intelligence systems capable of autonomous goal-directed behavior.
    Unlike traditional generative AI which just responds to prompts, agentic systems can plan, use tools, and correct their own errors.
    Memory is a crucial component of agentic AI, allowing agents to retain context across long interactions.
    """
    
    print("--- 1. Chunking ---")
    # Naive sentence chunking (splitting by period)
    chunks = [c.strip() for c in document.split('.') if c.strip()]
    for i, chunk in enumerate(chunks):
        print(f"Chunk {i+1}: {chunk}")
        
    print("\n--- 2. Generating Embeddings ---")
    # Generate vector embeddings for each chunk to capture their semantic meaning
    embeddings = []
    for chunk in chunks:
        # text-embedding-004 is the standard embedding model
        result = client.models.embed_content(
            model='text-embedding-004',
            contents=chunk
        )
        embeddings.append(result.embeddings[0].values)
    print(f"Generated embeddings for {len(chunks)} chunks. Vector dimension: {len(embeddings[0])}")
    
    print("\n--- 3. Retrieval ---")
    query = "Why is memory important for AI agents?"
    print(f"Query: {query}")
    
    # We must embed the user's query into the same vector space
    query_result = client.models.embed_content(
        model='text-embedding-004',
        contents=query
    )
    query_embedding = query_result.embeddings[0].values
    
    # Calculate similarity scores between the query and all chunks
    similarities = [cosine_similarity(query_embedding, emb) for emb in embeddings]
    
    # Retrieve the chunk with the highest similarity score
    best_idx = similarities.index(max(similarities))
    retrieved_chunk = chunks[best_idx]
    
    print(f"Best matching chunk (Score: {similarities[best_idx]:.3f}):")
    print(f"-> {retrieved_chunk}")
    
    print("\n--- 4. Generation (The 'G' in RAG) ---")
    # Pass the retrieved chunk as context to the LLM to generate a grounded answer
    prompt = f"Based on the following context, answer the question.\n\nContext: {retrieved_chunk}\n\nQuestion: {query}"
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt
    )
    print(f"Final Answer: {response.text}")

if __name__ == "__main__":
    run_rag_demo()
