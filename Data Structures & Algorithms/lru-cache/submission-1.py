from collections import OrderedDict

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lru = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.lru:
            return -1
        self.lru.move_to_end(key, last=False)
        return self.lru[key]
        

    def put(self, key: int, value: int) -> None:
        if key in self.lru:
            self.lru[key] = value
        elif len(self.lru) == self.capacity:
            self.lru.popitem(last=True)
            self.lru[key] = value
        else:
            self.lru[key] = value
        self.lru.move_to_end(key, last=False)