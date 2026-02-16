"""
In-memory event bus for pub/sub message passing within research-agent.
"""

from collections import defaultdict
from threading import Lock


class EventBus:
    """
    Simple in-memory publish/subscribe event bus.
    """
    def __init__(self):
        self._handlers = defaultdict(list)
        self._lock = Lock()

    def subscribe(self, event_name: str, handler):
        """Register a handler callable for a given event."""
        with self._lock:
            self._handlers[event_name].append(handler)

    def publish(self, event_name: str, payload=None):
        """Invoke all handlers registered for the event."""
        with self._lock:
            handlers = list(self._handlers.get(event_name, []))
        for h in handlers:
            try:
                h(payload)
            except Exception:
                # Handler errors should not break the bus
                pass
