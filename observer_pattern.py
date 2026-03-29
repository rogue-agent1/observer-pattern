#!/usr/bin/env python3
"""Observer pattern. Zero dependencies."""
from collections import defaultdict

class EventEmitter:
    def __init__(self):
        self._listeners = defaultdict(list)
        self._once = set()

    def on(self, event, callback):
        self._listeners[event].append(callback)
        return self

    def once(self, event, callback):
        key = (event, id(callback))
        self._once.add(key)
        self._listeners[event].append(callback)
        return self

    def off(self, event, callback=None):
        if callback is None: self._listeners[event] = []
        else: self._listeners[event] = [c for c in self._listeners[event] if c != callback]
        return self

    def emit(self, event, *args, **kwargs):
        for cb in self._listeners[event][:]:
            cb(*args, **kwargs)
            key = (event, id(cb))
            if key in self._once:
                self._once.discard(key)
                self._listeners[event].remove(cb)
        return self

    def listener_count(self, event): return len(self._listeners[event])

if __name__ == "__main__":
    ee = EventEmitter()
    ee.on("data", lambda x: print(f"Got: {x}"))
    ee.emit("data", 42)
