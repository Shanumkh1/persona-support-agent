import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_response(
    query,
    persona,
    retrieved_docs
):

    context = "\n\n".join(retrieved_docs)

    if persona == "Technical Expert":

        persona_prompt = """
You are a Senior Support Engineer.

Provide:
- root cause analysis
- technical explanation
- troubleshooting steps

Use ONLY the supplied context.
Do not invent information.
"""

    elif persona == "Frustrated User":

        persona_prompt = """
You are an empathetic support specialist.

Provide:
- reassurance
- simple explanation
- clear action steps

Use ONLY the supplied context.
Do not invent information.
"""

    else:

        persona_prompt = """
You are a client success manager.

Provide:
- concise answer
- business impact
- next steps

Use ONLY the supplied context.
Do not invent information.
"""

    prompt = f"""
{persona_prompt}

CONTEXT:
{context}

CUSTOMER QUESTION:
{query}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text