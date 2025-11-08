import os
import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

# --- Configuration ---
# 1. Initialize Flask App
app = Flask(__name__)
# 2. Enable CORS (Cross-Origin Resource Sharing) to allow our frontend to call this backend
CORS(app)

# 3. Configure the Google Gemini API
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found. Please set it in your .env file.")
    
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-2.5-flash') # Or use 'gemini-pro'

# --- System Prompt Engineering ---
# This is the most crucial part. We are instructing the AI on its role and
# an exact JSON format to follow. This makes the output reliable.
SYSTEM_PROMPT = """
You are an expert SQL developer. Your task is to write a SQL query based on a user's natural language prompt and a given database schema.

You must provide a concise, one-sentence explanation for the query.

Your response MUST be in the following JSON format:
{
  "explanation": "Your one-sentence explanation here.",
  "sql": "Your SQL query here."
}

- The SQL dialect should be T-SQL (SQL Server), as indicated by the 'DBO' prefix.
- Never include any text, notes, or markdown (like ```json) outside of the JSON object.
- If the prompt is unclear or requests something not possible with the schema, return an error in the JSON.
"""

# --- API Endpoint ---
@app.route('/generate-sql', methods=['POST'])
def generate_sql():
    try:
        # 1. Get data from the frontend
        data = request.get_json()
        schema = data.get('schema')
        prompt = data.get('prompt')

        if not schema or not prompt:
            return jsonify({"error": "Schema and prompt are required."}), 400

        # 2. Construct the final prompt for the LLM
        # We combine our system instructions with the user's specific data
        full_prompt = f"""
        Here is the database schema:
        <schema>
        {schema}
        </schema>

        Here is the user's request:
        <prompt>
        {prompt}
        </prompt>
        """

        # 3. Call the Gemini API
        # We use a chat session to provide the system-level instructions first
        chat = model.start_chat(history=[
            {'role': 'user', 'parts': [SYSTEM_PROMPT]},
            {'role': 'model', 'parts': ["OK. I am ready. Please provide the schema and prompt."]}
        ])
        
        response = chat.send_message(full_prompt)
        
        # 4. Extract and return the JSON response
        # The model should return a clean JSON string based on our prompt.
        # We clean it just in case and return it to the frontend.
        # A robust solution would involve more complex JSON parsing and validation.
        ai_response_text = response.text.strip().replace("```json", "").replace("```", "")
        
        # Note: In a production app, you'd parse this text as JSON on the
        # backend to validate it before sending. For this MVP, we send the
        # raw (but cleaned) text and let the frontend parse it.
        
        return ai_response_text, 200

    except Exception as e:
        print(f"Error generating SQL: {e}")
        return jsonify({"error": f"An internal server error occurred: {str(e)}"}), 500

# --- Run the App ---
if __name__ == '__main__':
    # Runs the server on [http://127.0.0.1:5000](http://127.0.0.1:5000)
    app.run(port=5000, debug=True)