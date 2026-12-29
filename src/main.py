from fastapi import FastAPI
from src.chat import router as chat_router
from src.health import router as health_router

app = FastAPI(title="sai chatbot API", version="1.0.0")

app.include_router(chat_router)
app.include_router(health_router)

@app.get("/")
def home():
    return {"message": "sai chatbot API is running"}

# from src.ui import router as ui_router
# app.include_router(ui_router)
