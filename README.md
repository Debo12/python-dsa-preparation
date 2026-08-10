# python-dsa-preparation
From fundamentals to interview preparation: Data Structures, Algorithms, coding patterns, and problem solutions implemented in Python.

## Hash Map notes

### What is a hash table?

A hash table (or hash map) stores data as **key-value pairs**. When a key is inserted, a **hash function** converts it into a number. That number decides the index, also called a **bucket**, in the underlying array where the pair is stored.

Example: `"name" -> "Debojyoti"`

Different keys can sometimes produce the same bucket index. This is called a **collision**, and the hash table needs a way to handle it.

### Collision handling

- **Separate chaining:** Each bucket holds a list of key-value pairs. If two keys have the same hash, store both pairs in that list. A linked list can also be used instead of a Python list.
- **Linear probing (open addressing):** Store one pair per array position. If the calculated position is already occupied, check the next position, then the next, until an empty one is found.

This project uses **separate chaining**: every occupied bucket contains a list, and the code searches that list for the requested key.

### Important points to remember

- A good hash function spreads keys across buckets as evenly as possible.
- When adding an existing key, update its value instead of adding a duplicate key-value pair.
- Searching, inserting, and updating are usually **O(1)** on average.
- In the worst case, many keys collide in one bucket, making an operation **O(n)**.
- Keeping the table from becoming too full helps performance. Real hash maps usually resize and rehash when the load factor becomes high.

### Interview quick review

- Be ready to explain the difference between a **hash function** (creates an index) and collision resolution (handles duplicate indexes).
- Mention average-case `O(1)` lookup, insert, and delete, plus worst-case `O(n)` when collisions are excessive.
- Common uses: counting frequencies, checking duplicates, caching, and finding complements in problems such as Two Sum.
- When asked to design a hash map, discuss collisions, updating an existing key, deletion, and resizing.
