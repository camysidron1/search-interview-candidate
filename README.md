# Search Interview

## The Problem

You're building a **search service for a technical knowledge base**. Your team maintains a corpus of several hundred technical documents — Kubernetes concepts, task guides, and tutorials. Engineers need a way to search this corpus and find relevant documents quickly.

Your job: build a search API that returns relevant results for natural language queries.

## What You Have

```
app/
  main.py              # FastAPI skeleton with a /search endpoint stub
  requirements.txt     # Base dependencies (add whatever you need)
corpus/                # ~365 markdown documents (the knowledge base)
```

## Getting Started

```bash
cd app
pip install -r requirements.txt
uvicorn main:app --reload
```

Then try: `http://localhost:8000/search?q=pod+crash+loop`

## What We're Looking For

- A working search API that returns relevant results
- Your approach to relevance and ranking
- How you use your tools (including your coding agent)
- How you iterate and improve

There's no single "right" answer. We care more about your reasoning and approach than a perfect implementation. Use whatever tools, libraries, and approaches you'd like.

## Example Queries to Try

- `pod crash loop`
- `how to set up monitoring`
- `database connection timeout`
- `TLS certificate expiry`
- `why is the API slow`
