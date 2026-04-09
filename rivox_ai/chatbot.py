import requests
import os

API_KEY = os.getenv("OPENROUTER_API_KEY")

def chatbot_response(message):

    # ✅ Quick replies (no API call)
    if message.lower() in ["hi", "hello", "hey"]:
        return "Hey! 😊 How can I help you?"

    if message.lower() in ["who are you"]:
        return "I’m Rivox AI 🤖 — your personal assistant."

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:5000",
        "X-Title": "Rivox AI"
    }

    data = {
        "model": "meta-llama/llama-3-8b-instruct",
        "messages": [
            {
                "role": "system",
                "content": "You are Rivox AI, a smart assistant. Reply shortly for greetings. Give clear and simple answers for questions. Do not give very long paragraphs."
            },
            {
                "role": "user",
                "content": message
            }
        ],
        "max_tokens": 120,
        "temperature": 0.7
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        result = response.json()

        if "choices" in result:
            return result["choices"][0]["message"]["content"]
        else:
            return f"Error: {result}"

    except Exception as e:
        return f"Error: {str(e)}"