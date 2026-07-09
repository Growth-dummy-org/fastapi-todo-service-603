from fastapi import FastAPI

from . import store
from .models import Todo

# build variant 5
app = FastAPI(title="Todo service", version="0.1.5")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/todos")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/todos")
def create(item: Todo):
    store.add(item.name)
    return item
