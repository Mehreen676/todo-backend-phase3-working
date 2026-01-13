from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"])

@app.get("/")
def home():
    return {"service": "Todo Backend API", "status": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}