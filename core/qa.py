import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:1.5b" 

def answer_question(transcript: str, question: str) -> str:

    # Keep the context manageable for Ollama
    max_context = 10000
    context = transcript[:max_context]

    prompt = f"""
You are an AI video assistant.

Answer the user's question using ONLY the video transcript below.

If the answer is not present in the transcript, say:
"I couldn't find that information in the video."

Give a short and direct answer.

Video transcript:
{context}

User question:
{question}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_predict": 200,
            },
        },
        timeout=600,
    )

    response.raise_for_status()

    return response.json()["response"] 