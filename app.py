from fastapi import FastAPI
from routes import upload, chat
from routes.health import router as health_router

app = FastAPI(
    title="RAG Document Assistant",
    version="1.0.0"
)

app.include_router(upload.router)
app.include_router(chat.router)
app.include_router(health_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to RAG Document Assistant"
    }