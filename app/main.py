from fastapi import FastAPI

app = FastAPI(
    title="Shop API",
    description="A production-style DevOps portfolio application",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Shop API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
