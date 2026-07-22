from fastapi import FastAPI

app = FastAPI(
    title="Enterprise AI Knowledge Assistant",
    description="AI-powered Enterprise Knowledge Assistant built with FastAPI",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Enterprise AI Knowledge Assistant 🚀"
    }

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "version": "1.0.0"
    }