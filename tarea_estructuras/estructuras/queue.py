"""Queue data structure implementation."""


class Queue:
    """A classic First-In, First-Out (FIFO) queue."""

    def __init__(self):
        """Initialize an empty queue."""
        self._items = []

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.pop(0)

    def front(self):
        """Return the front item without removing it.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("front from empty queue")
        return self._items[0]

    def is_empty(self):
        """Return True if the queue has no elements, otherwise False."""
        return len(self._items) == 0

    def size(self):
        """Return the number of elements in the queue."""
        return len(self._items)

    def __repr__(self):
        """Return a developer-friendly representation of the queue."""
        return f"Queue({self._items})"
