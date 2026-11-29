from fastapi import FastAPI

app = FastAPI(title="Bingo Server Manager")

@app.get("/health")
def health_check():
    return {"status": "ok"}