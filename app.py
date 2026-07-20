import os
from flask import Flask, request, jsonify
from google import genai

app = Flask(__name__)

# Configure the Gemini API key from the environment variable
api_key = os.environ.get("GEMINI_API_KEY")
if api_key:
    print("Success: GEMINI_API_KEY environment variable set.")

else:
    print("Warning: GEMINI_API_KEY environment variable not set. Please set it before making requests.")

@app.route('/generate', methods=['POST'])
def generate_text():
    try:
        data = request.get_json()
        
        if not data or 'prompt' not in data:
            return jsonify({"error": "Please provide a 'prompt' string in the JSON body."}), 400
            
        prompt = data['prompt']
        

        client = genai.Client()

        interaction = client.interactions.create(
            model="gemini-3.5-flash",
            input="Explain how AI works in a few words"
        )

        print(interaction.output_text)
        
        return jsonify({
            "success": True,
            "response": interaction.output_text
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
