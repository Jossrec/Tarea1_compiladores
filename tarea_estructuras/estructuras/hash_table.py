"""Hash table data structure implementation using separate chaining."""


class HashTable:
    """A simple hash table that resolves collisions via separate chaining."""

    def __init__(self, capacity=10):
        """Initialize the hash table.

        Args:
            capacity (int): Number of buckets to allocate.

        Raises:
            ValueError: If capacity is not a positive integer.
        """
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("capacity must be a positive integer")

        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _hash(self, key):
        """Compute the bucket index for a given key."""
        return hash(key) % self._capacity

    def put(self, key, value):
        """Insert a new key-value pair or update an existing key."""
        index = self._hash(key)
        bucket = self._buckets[index]

        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self._size += 1

    def get(self, key):
        """Return the value for the given key.

        Raises:
            KeyError: If the key does not exist.
        """
        index = self._hash(key)
        bucket = self._buckets[index]

        for existing_key, value in bucket:
            if existing_key == key:
                return value

        raise KeyError(f"Key not found: {key}")

    def remove(self, key):
        """Remove the key-value pair for the given key.

        Raises:
            KeyError: If the key does not exist.
        """
        index = self._hash(key)
        bucket = self._buckets[index]

        for i, (existing_key, value) in enumerate(bucket):
            if existing_key == key:
                bucket.pop(i)
                self._size -= 1
                return value

        raise KeyError(f"Key not found: {key}")

    def contains_key(self, key):
        """Return True if the key exists in the table, otherwise False."""
        index = self._hash(key)
        bucket = self._buckets[index]
        for existing_key, _ in bucket:
            if existing_key == key:
                return True
        return False

    def keys(self):
        """Return a list with all keys in the table."""
        return [key for bucket in self._buckets for key, _ in bucket]

    def values(self):
        """Return a list with all values in the table."""
        return [value for bucket in self._buckets for _, value in bucket]

    def items(self):
        """Return a list of (key, value) tuples in the table."""
        return [item for bucket in self._buckets for item in bucket]

    def size(self):
        """Return the number of key-value pairs in the table."""
        return self._size

    def __repr__(self):
        """Return a developer-friendly representation of the hash table."""
        return f"HashTable(capacity={self._capacity}, items={self.items()})"
