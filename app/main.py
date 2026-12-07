from fastapi import FastAPI

app = FastAPI(title="Checklist Service API", version="0.1.0")

@app.get("/")
def read_root():
    return {"message": "Hello, DevOps! Сервис чек-листов запущен."}

@app.get("/health")
def health_check():
    return {"status": "ok"}
