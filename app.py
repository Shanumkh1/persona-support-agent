from src.classifier import classify_persona
from src.rag import RAGPipeline
from src.generator import generate_response
from src.escalation import (
    should_escalate,
    create_handoff
)

rag = RAGPipeline()

print("\n====================================")
print("Persona Adaptive Customer Support")
print("Type 'exit' to quit")
print("====================================\n")

conversation_history = []

while True:

    user_query = input("You: ")

    if user_query.lower() == "exit":
        break

    conversation_history.append(
        {
            "role": "user",
            "message": user_query
        }
    )

    persona_result = classify_persona(
        user_query
    )

    persona = persona_result["persona"]

    retrieval = rag.retrieve(
        user_query,
        k=3
    )

    docs = retrieval["documents"][0]

    sources = [
        item["source"]
        for item in retrieval["metadatas"][0]
    ]

    print("\nDetected Persona:")
    print(persona)

    print("\nRetrieved Sources:")
    print(sources)

    if should_escalate(
        user_query,
        len(docs)
    ):

        print("\nESCALATED TO HUMAN SUPPORT\n")

        handoff = create_handoff(
            persona=persona,
            query=user_query,
            docs_used=sources,
            conversation_history=conversation_history
        )

        print(handoff)

        continue

    response = generate_response(
        query=user_query,
        persona=persona,
        retrieved_docs=docs
    )

    print("\nAgent:")
    print(response)

    conversation_history.append(
        {
            "role": "assistant",
            "message": response
        }
    )

    print("\n----------------------------------")