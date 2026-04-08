"""Demonstration script for classic data structures."""

from estructuras.stack import Stack
from estructuras.queue import Queue
from estructuras.hash_table import HashTable


def demo_stack():
    """Run a simple stack demonstration."""
    print("=== Stack Demo ===")
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.push(30)
    print(f"Stack after pushes: {stack}")

    popped = stack.pop()
    print(f"Popped element: {popped}")
    print(f"Top element now: {stack.peek()}")
    print(f"Current size: {stack.size()}")
    print()


def demo_queue():
    """Run a simple queue demonstration."""
    print("=== Queue Demo ===")
    queue = Queue()
    queue.enqueue("A")
    queue.enqueue("B")
    queue.enqueue("C")
    print(f"Queue after enqueues: {queue}")

    dequeued = queue.dequeue()
    print(f"Dequeued element: {dequeued}")
    print(f"Front element now: {queue.front()}")
    print(f"Current size: {queue.size()}")
    print()


def demo_hash_table():
    """Run a simple hash table demonstration."""
    print("=== HashTable Demo ===")
    table = HashTable(capacity=5)
    table.put("name", "Alice")
    table.put("age", 25)
    table.put("city", "Monterrey")
    print(f"Initial items: {table.items()}")

    age = table.get("age")
    print(f"Retrieved value for 'age': {age}")

    table.put("age", 26)
    print(f"Updated 'age': {table.get('age')}")

    removed = table.remove("city")
    print(f"Removed 'city' value: {removed}")

    print(f"Keys: {table.keys()}")
    print(f"Items: {table.items()}")
    print()


if __name__ == "__main__":
    demo_stack()
    demo_queue()
    demo_hash_table()
