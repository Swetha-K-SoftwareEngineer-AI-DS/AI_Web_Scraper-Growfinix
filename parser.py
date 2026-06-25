import ollama


def extract_information(text, query):

    prompt = f"""
You are an intelligent information extraction system.

Carefully analyze the webpage content and answer the user's request.

User Request:
{query}

Webpage Content:
{text[:20000]}

If the requested information exists, extract it exactly.
If multiple items exist, list them clearly.
Return only the answer.
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]