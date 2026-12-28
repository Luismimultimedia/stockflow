from fastapi import FastAPI

app = FastAPI(
    title="Stockflow API",
    description="Inventory and order management system.",
    version="0.1.0",
)

@app.get("/health", tags=["Health"])
def health_check() -> dict[str,str]:
    return {
        "status": "ok",
        "environment": "development"
    }
