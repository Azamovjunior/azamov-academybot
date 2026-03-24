import requests
from config import GROQ_API_KEY

def ask_ai(message):
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "llama3-70b-8192",
        "messages": [
            {
                "role": "system",
                "content": "Sen Azamov Academy sun'iy intellekt yordamchisisan. Uzbek tilida javob ber."
            },
            {"role": "user", "content": message}
        ]
    }

    res = requests.post(url, json=data, headers=headers)
    return res.json()['choices'][0]['message']['content']
