import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def classify_persona(user_message: str):

    prompt = f"""
Classify the user into EXACTLY one persona:

1. Technical Expert
2. Frustrated User
3. Business Executive

Return ONLY valid JSON.

{{
  "persona": "...",
  "reason": "..."
}}

User Message:
{user_message}
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                "response_mime_type": "application/json"
            }
        )

        return json.loads(response.text)

    except Exception:
        return {
            "persona": "Frustrated User",
            "reason": "Fallback classification"
        }


if __name__ == "__main__":
    result = classify_persona(
        "Can you explain the API authentication failure and provide logs?"
    )
    print(result)