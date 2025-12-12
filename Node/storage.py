class KeyValueStore:
    def __init__(self):
        self.store = {}

    def put(self, key: str, value: str):
        self.store[key] = value
        return True

    def get(self, key: str):
        return self.store.get(key, None)
