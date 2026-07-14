from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="correlation-api")

class Item(BaseModel):
    name: str
    value: str

@app.get("/health")
def health():
    return {"status": "ok", "service": "correlation-api"}

@app.post("/submit")
def submit(item: Item):
    return {"received": item.dict()}
