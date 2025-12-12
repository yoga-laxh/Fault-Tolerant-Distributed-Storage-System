import hashlib
import bisect

class ConsistentHashRing:
    def __init__(self, replicas=100):
        self.replicas = replicas
        self.ring = []
        self.nodes = {}

    def _hash(self, key: str):
        h = hashlib.sha256(key.encode()).hexdigest()
        return int(h, 16)

    def add_node(self, node_id: str):
        for i in range(self.replicas):
            virtual_node = f"{node_id}#{i}"
            h = self._hash(virtual_node)
            self.ring.append(h)
            self.nodes[h] = node_id
        self.ring.sort()

    def remove_node(self, node_id: str):
        to_delete = []
        for h, n in self.nodes.items():
            if n == node_id:
                to_delete.append(h)

        for h in to_delete:
            del self.nodes[h]
            self.ring.remove(h)

    def get_node(self, key: str):
        if not self.ring:
            return None
        h = self._hash(key)
        idx = bisect.bisect(self.ring, h)
        if idx == len(self.ring):
            idx = 0
        return self.nodes[self.ring[idx]]
