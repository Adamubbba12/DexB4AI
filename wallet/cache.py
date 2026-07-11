"""
wallet/cache.py
"""

import time


class MemoryCache:

    def __init__(self, ttl=60):
        self.ttl = ttl
        self.cache = {}

    def get(self, key):
        item = self.cache.get(key)

        if item is None:
            return None

        if time.time() > item["expires"]:
            del self.cache[key]
            return None

        return item["value"]

    def set(self, key, value):
        self.cache[key] = {
            "value": value,
            "expires": time.time() + self.ttl,
        }

    def delete(self, key):
        self.cache.pop(key, None)

    def clear(self):
        self.cache.clear()
