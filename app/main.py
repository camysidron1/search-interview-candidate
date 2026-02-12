from fastapi import FastAPI, Query

app = FastAPI(title="Knowledge Base Search")


@app.get("/search")
async def search(q: str = Query(..., description="Search query")):
    """Search the knowledge base. This is your starting point — make it work."""
    return {
        "query": q,
        "results": [],
        "total": 0,
    }


@app.get("/health")
async def health():
    return {"status": "ok"}
