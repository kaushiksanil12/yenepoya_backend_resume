import requests
import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

def analyze_with_groq(prompt):
    """
    Send a prompt to Groq's LLM API (OpenAI-compatible), return AI advice.
    """
    payload = {
        "model": "llama-3.3-70b-versatile",  # change to a different model if desired (e.g. mixtral-8x7b-32768)
        "messages": [
            {"role": "system", "content": "You are a career advice assistant for backend developers."},
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 1024
    }
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    try:
        response = requests.post(GROQ_API_URL, json=payload, headers=headers)
        result = response.json()
        print("-- Groq API JSON --")
        print(result)
        reply = ""
        if result.get("choices") and result["choices"][0].get("message"):
            reply = result["choices"][0]["message"]["content"]
        return {"response": reply}
    except Exception as e:
        return {"error": "Groq API call failed", "details": str(e)}
