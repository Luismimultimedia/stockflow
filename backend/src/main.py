from fastapi import FastAPI
from src.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Inventory and order management system.",
    version=settings.app_version,
    debug=settings.debug,
)

@app.get("/health", tags=["Health"])
def health_check() -> dict[str,str]:
    return {
        "status": "ok",
        "environment": "development"
    }
