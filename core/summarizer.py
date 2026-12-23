
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:1.5b"


def ask_ollama(prompt: str, max_tokens: int = 1200) -> str:
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_predict": max_tokens,
                "repeat_penalty": 1.1,
            },
        },
        timeout=600,
    )
    response.raise_for_status()

    result = response.json().get("response", "").strip()

    if not result:
        raise RuntimeError("Ollama returned an empty response.")

    return result


def summarize_text(text: str) -> str:
    if not text or not text.strip():
        return "No transcript available to summarize."

    # Split the transcript so the small model can process
    # all major topics instead of overlooking later content.
    chunk_size = 3500
    chunks = [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]

    chunk_summaries = []

    for index, chunk in enumerate(chunks, start=1):
        prompt = f"""
You are an educational video summarization assistant.

Analyze transcript part {index} of {len(chunks)}.

Write a DETAILED summary of this part.
Include:
- Every major topic discussed
- Important facts and explanations
- Definitions and technical terms
- Examples mentioned by the speaker
- Processes, steps, and lists
- Important names, numbers, and conclusions

Use headings and bullet points.
Do not invent facts or add outside information.
Do not give a generic overview instead of details.
Cover all important information in this transcript part.

TRANSCRIPT PART:
{chunk}

Write the detailed notes now:
"""
        chunk_summary = ask_ollama(prompt, max_tokens=900)
        chunk_summaries.append(
            f"NOTES FROM PART {index}:\n{chunk_summary}"
        )

    combined_notes = "\n\n".join(chunk_summaries)

    final_prompt = f"""
You are a professional educational summarizer.

Create a comprehensive, detailed summary in English
using ALL the notes below.

Do not discard important topics simply to make the answer short.
Combine repeated ideas, but preserve unique facts and details.
Do not add information that is absent from the notes.

Use this structure:

# 1. Video Overview
Explain the main subject and purpose.

# 2. Detailed Topic-by-Topic Explanation
Explain every major topic in separate subsections.
Include key details and examples from the notes.

# 3. Important Concepts and Definitions
Explain each important term.

# 4. Examples and Practical Applications
Include the examples and applications mentioned.

# 5. Important Steps or Processes
Describe each process in the correct order.

# 6. Key Takeaways
List the important lessons as bullet points.

# 7. Conclusion
Summarize the main message of the video.

NOTES FROM THE COMPLETE TRANSCRIPT:
{combined_notes}

Generate the detailed final summary now.
"""

    return ask_ollama(final_prompt, max_tokens=2500)
 