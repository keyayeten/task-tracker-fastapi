from fastapi import FastAPI

app = FastAPI(title="FastAPI Docker Test")


@app.get("/")
async def root():
    return {"message": "Hello from FastAPI in Docker!"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
