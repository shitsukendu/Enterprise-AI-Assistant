from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.database import router as database_router
from app.api.routes.users import router as users_router
from app.api.routes.documents import router as documents_router
from app.api.routes.chat import router as chat_router
from app.api.routes.chat_history import router as chat_history_router

app = FastAPI(
    title="Enterprise AI Knowledge Assistant",
    description="Enterprise AI Knowledge Assistant API",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(database_router)
app.include_router(users_router)
app.include_router(documents_router)
app.include_router(chat_router)
app.include_router(chat_history_router)

@app.get("/")
async def root():
    return {
        "message": "Enterprise AI Knowledge Assistant API",
        "status": "running"
    }