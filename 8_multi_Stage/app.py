from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from Multi-Stage Docker!"}

@app.get("/health")
def health():
    return {"status": "healthy"}