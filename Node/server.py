from fastapi import FastAPI
from storage import KeyValueStore

app = FastAPI()
kv = KeyValueStore()

NODE_ID = None  # will be set in main()

@app.get("/health")
def health():
    return {"status": "UP", "node": NODE_ID}

@app.put("/store/{key}")
def write_value(key: str, value: str):
    kv.put(key, value)
    return {"status": "OK", "node": NODE_ID}

@app.get("/store/{key}")
def read_value(key: str):
    value = kv.get(key)
    if value is None:
        return {"status": "NOT_FOUND", "node": NODE_ID}
    return {"status": "OK", "value": value, "node": NODE_ID}
