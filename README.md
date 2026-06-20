# Persona Adaptive Customer Support Agent

## Project Overview

This project is an AI-powered customer support assistant that adapts its responses based on customer personas.

The system:

* Detects customer personas
* Retrieves relevant information from a knowledge base
* Generates persona-specific responses
* Escalates sensitive issues to human support
* Produces structured handoff summaries

Supported personas:

* Technical Expert
* Frustrated User
* Business Executive

---

## Tech Stack

### Backend

* Python 3.11+

### LLM

* Google Gemini 2.5 Flash

### RAG Components

* Sentence Transformers
* ChromaDB
* LangChain Text Splitters

### Storage

* Local Chroma Vector Database

### Interface

* Command Line Interface (CLI)

---

## Architecture Diagram

User Query

↓

Persona Detection

↓

Knowledge Retrieval (RAG)

↓

Adaptive Response Generation

↓

Escalation Check

↓

Human Handoff Summary

---

## Persona Detection Strategy

The system classifies users into one of three personas.

### Technical Expert

Characteristics:

* Technical terminology
* API-related questions
* Logs and configuration requests

Response Style:

* Detailed
* Technical
* Troubleshooting focused

### Frustrated User

Characteristics:

* Emotional language
* Repeated complaints
* Urgent requests

Response Style:

* Empathetic
* Reassuring
* Action-oriented

### Business Executive

Characteristics:

* Business impact focus
* Resolution timelines
* Outcome-driven communication

Response Style:

* Concise
* Impact-focused
* Minimal technical jargon

---

## RAG Pipeline Design

### Document Loading

Support documents are stored in the data directory.

### Chunking Strategy

Documents are split using RecursiveCharacterTextSplitter.

* Chunk Size: 500
* Chunk Overlap: 50

### Embeddings

Model:

* all-MiniLM-L6-v2

### Vector Database

* ChromaDB

### Retrieval Strategy

* Semantic similarity search
* Top-K retrieval
* Relevant chunks returned with metadata

Metadata includes:

* Source document
* Chunk identifier

---

## Escalation Logic

The system escalates conversations when:

* Billing issues occur
* Refund requests occur
* Legal concerns arise
* Sensitive account issues occur
* No relevant information is available

Escalated conversations generate a structured handoff summary.

---

## Human Handoff Summary

Generated summary includes:

* Detected persona
* User issue
* Conversation history
* Retrieved documents
* Attempted actions
* Recommended next steps

Example:

```json
{
  "persona": "Frustrated User",
  "issue": "Refund request",
  "documents_used": [
    "refund_policy.txt"
  ],
  "recommendation": "Human review required"
}
```

---

## Setup Instructions

### Clone Repository

```bash
git clone <repository-url>
cd persona-support-agent
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a .env file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Run Application

```bash
python app.py
```

---

## Example Queries

### Technical Expert

Can you explain the API authentication failure and provide logs?

### Frustrated User

Nothing works! I've tried everything and I'm frustrated.

### Business Executive

How will this impact operations and when will it be resolved?

### Escalation Example

I want a refund for duplicate billing charges immediately.

---

## Project Structure

```text
persona-support-agent/

data/
src/

app.py
README.md
requirements.txt
```

---

## Known Limitations

* Small knowledge base
* CLI interface only
* Basic escalation rules
* Limited conversation memory
* Dependent on available documentation

---

## Future Improvements

* Streamlit UI
* Multi-turn memory
* Confidence scoring
* Advanced escalation workflows
* Human approval dashboard

---

## Conclusion

This project demonstrates practical implementation of:

* Persona Detection
* Retrieval-Augmented Generation (RAG)
* Adaptive Customer Support Responses
* Human Escalation
* Structured Handoff Summaries

The system provides grounded and context-aware customer support while adapting communication style to different customer personas.
