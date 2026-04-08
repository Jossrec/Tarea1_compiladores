# tarea_estructuras

Educational Python project that implements classic data structures from scratch using clean OOP design.

## Project Description

This project contains three fundamental data structures:

- `Stack` (LIFO)
- `Queue` (FIFO)
- `HashTable` (key-value map with collision handling)

The implementations are intended for learning and understanding internal behavior, including edge-case handling and exceptions.

## Data Structures and Operations

### 1. Stack (`estructuras/stack.py`)

List-based LIFO structure.

Implemented operations:

- `push(item)`
- `pop()`
- `peek()`
- `is_empty()`
- `size()`

Behavior:

- `pop()` and `peek()` raise `IndexError` if the stack is empty.

### 2. Queue (`estructuras/queue.py`)

List-based FIFO structure.

Implemented operations:

- `enqueue(item)`
- `dequeue()`
- `front()`
- `is_empty()`
- `size()`

Behavior:

- `dequeue()` and `front()` raise `IndexError` if the queue is empty.

### 3. HashTable (`estructuras/hash_table.py`)

Fixed-size array of buckets, where each bucket stores a list of `(key, value)` pairs.

Implemented operations:

- `put(key, value)`
- `get(key)`
- `remove(key)`
- `contains_key(key)`
- `keys()`
- `values()`
- `items()`
- `size()`

Behavior:

- Collisions are handled via **separate chaining**.
- Inserting an existing key updates its value.
- `get()` and `remove()` raise `KeyError` when the key is not found.

## Design Decisions

- **Stack**: implemented with a Python list.
- **Queue**: implemented with a Python list.
- **HashTable**: implemented with a fixed-size list of buckets and separate chaining.

## Project Structure

```text
tarea_estructuras/
│
├── estructuras/
│   ├── stack.py
│   ├── queue.py
│   └── hash_table.py
│
├── main.py
├── tests.py
└── README.md
```

## How to Run

From inside the `tarea_estructuras` directory:

```bash
python main.py
python -m unittest tests.py
```

## Test Coverage

The `tests.py` module includes meaningful unit tests for:

- **Stack**:
  - push/pop LIFO behavior
  - peek behavior
  - empty stack exceptions
- **Queue**:
  - enqueue/dequeue FIFO behavior
  - front behavior
  - empty queue exceptions
- **HashTable**:
  - insert and retrieve
  - update existing key
  - remove key and error cases
  - `contains_key`
  - collision handling via forced hash collisions
