"""Unit tests for stack, queue, and hash table implementations."""

import unittest

from estructuras.hash_table import HashTable
from estructuras.queue import Queue
from estructuras.stack import Stack


class TestStack(unittest.TestCase):
    """Test cases for the Stack class."""

    def test_push_pop_behavior(self):
        """Stack should follow LIFO order for push and pop."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)

        self.assertEqual(stack.size(), 3)
        self.assertEqual(stack.pop(), 3)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.pop(), 1)
        self.assertTrue(stack.is_empty())

    def test_peek(self):
        """Peek should return the top element without removing it."""
        stack = Stack()
        stack.push("x")
        stack.push("y")

        self.assertEqual(stack.peek(), "y")
        self.assertEqual(stack.size(), 2)

    def test_empty_exceptions(self):
        """Pop and peek should raise IndexError on an empty stack."""
        stack = Stack()

        with self.assertRaises(IndexError):
            stack.pop()

        with self.assertRaises(IndexError):
            stack.peek()


class TestQueue(unittest.TestCase):
    """Test cases for the Queue class."""

    def test_enqueue_dequeue_behavior(self):
        """Queue should follow FIFO order for enqueue and dequeue."""
        queue = Queue()
        queue.enqueue(1)
        queue.enqueue(2)
        queue.enqueue(3)

        self.assertEqual(queue.size(), 3)
        self.assertEqual(queue.dequeue(), 1)
        self.assertEqual(queue.dequeue(), 2)
        self.assertEqual(queue.dequeue(), 3)
        self.assertTrue(queue.is_empty())

    def test_front(self):
        """Front should return the first element without removing it."""
        queue = Queue()
        queue.enqueue("a")
        queue.enqueue("b")

        self.assertEqual(queue.front(), "a")
        self.assertEqual(queue.size(), 2)

    def test_empty_exceptions(self):
        """Dequeue and front should raise IndexError on an empty queue."""
        queue = Queue()

        with self.assertRaises(IndexError):
            queue.dequeue()

        with self.assertRaises(IndexError):
            queue.front()


class CollisionKey:
    """Simple key class that forces collisions by returning a constant hash."""

    def __init__(self, value):
        """Initialize the key with an underlying value."""
        self.value = value

    def __hash__(self):
        """Return a constant hash to force collisions."""
        return 1

    def __eq__(self, other):
        """Compare keys by value."""
        return isinstance(other, CollisionKey) and self.value == other.value


class TestHashTable(unittest.TestCase):
    """Test cases for the HashTable class."""

    def test_insert_and_retrieve(self):
        """Put should store values and get should retrieve them."""
        table = HashTable()
        table.put("name", "Ana")
        table.put("country", "Mexico")

        self.assertEqual(table.get("name"), "Ana")
        self.assertEqual(table.get("country"), "Mexico")
        self.assertEqual(table.size(), 2)

    def test_update_existing_key(self):
        """Putting the same key again should update the value."""
        table = HashTable()
        table.put("age", 20)
        table.put("age", 21)

        self.assertEqual(table.get("age"), 21)
        self.assertEqual(table.size(), 1)

    def test_remove_key(self):
        """Remove should delete existing keys and raise for missing keys."""
        table = HashTable()
        table.put("x", 100)

        self.assertEqual(table.remove("x"), 100)
        self.assertEqual(table.size(), 0)

        with self.assertRaises(KeyError):
            table.get("x")

        with self.assertRaises(KeyError):
            table.remove("x")

    def test_contains_key(self):
        """contains_key should correctly report key presence."""
        table = HashTable()
        table.put("active", True)

        self.assertTrue(table.contains_key("active"))
        self.assertFalse(table.contains_key("missing"))

    def test_collision_handling(self):
        """Hash table should keep data correct even when collisions happen."""
        table = HashTable(capacity=2)
        key1 = CollisionKey("first")
        key2 = CollisionKey("second")

        table.put(key1, "value1")
        table.put(key2, "value2")

        self.assertEqual(table.get(key1), "value1")
        self.assertEqual(table.get(key2), "value2")
        self.assertEqual(table.size(), 2)


if __name__ == "__main__":
    unittest.main()
