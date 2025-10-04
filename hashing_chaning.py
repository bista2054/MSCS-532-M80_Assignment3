import random

class HashNode:
    """Node for chaining in hash table"""

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    """Hash Table implementation with chaining collision resolving"""

    def __init__(self, capacity=8, load_factor_threshold=0.75):
        """Initializing hash table"""
        self.capacity = capacity
        self.size = 0
        self.load_factor_threshold = load_factor_threshold
        self.buckets = [None] * self.capacity

        # Initializing universal hash function parameters
        self.p = 10 ** 9 + 7
        self.a = random.randint(1, self.p - 1)
        self.b = random.randint(0, self.p - 1)

    def _universal_hash(self, key):
        """Computing hash using universal hashing"""
        if isinstance(key, str):
            key_hash = sum(ord(c) * (31 ** i) for i, c in enumerate(key))
        elif isinstance(key, (int, float)):
            key_hash = int(key)
        else:
            key_hash = hash(key)

        return ((self.a * key_hash + self.b) % self.p) % self.capacity

    def _hash(self, key):
        """Wrapping hash function"""
        return self._universal_hash(key)

    def _resize(self, new_capacity):
        """Resizing table and rehashing elements"""
        old_buckets = self.buckets
        self.capacity = new_capacity
        self.buckets = [None] * new_capacity
        self.size = 0

        for head in old_buckets:
            current = head
            while current:
                self.insert(current.key, current.value)
                current = current.next

    def insert(self, key, value):
        """Inserting key-value pair"""
        if self.load_factor() >= self.load_factor_threshold:
            self._resize(self.capacity * 2)

        index = self._hash(key)
        current = self.buckets[index]
        while current:
            if current.key == key:
                current.value = value  # Updating existing key
                return
            current = current.next

        new_node = HashNode(key, value)
        new_node.next = self.buckets[index]
        self.buckets[index] = new_node
        self.size += 1

    def search(self, key):
        """Searching for value associated with key"""
        index = self._hash(key)
        current = self.buckets[index]

        while current:
            if current.key == key:
                return current.value
            current = current.next

        return None

    def delete(self, key):
        """Deleting key-value pair"""
        index = self._hash(key)
        current = self.buckets[index]
        prev = None

        while current:
            if current.key == key:
                if prev:
                    prev.next = current.next
                else:
                    self.buckets[index] = current.next
                self.size -= 1
                return True
            prev = current
            current = current.next

        return False

    def load_factor(self):
        """Calculating current load factor"""
        return self.size / self.capacity

    def __contains__(self, key):
        """Supporting 'in' operator"""
        return self.search(key) is not None

    def __getitem__(self, key):
        """Supporting getting item using bracket notation"""
        result = self.search(key)
        if result is None:
            raise KeyError(f"Key '{key}' not found")
        return result

    def __setitem__(self, key, value):
        """Supporting setting item using bracket notation"""
        self.insert(key, value)

    def __len__(self):
        """Returning number of elements"""
        return self.size

    def display(self):
        """Displaying hash table structure"""
        print(f"Hash Table (size: {self.size}, capacity: {self.capacity}, load factor: {self.load_factor():.2f})")
        for i in range(self.capacity):
            chain = []
            current = self.buckets[i]
            while current:
                chain.append(f"({current.key}: {current.value})")
                current = current.next
            if chain:
                print(f"Bucket {i}: {' -> '.join(chain)}")


def demonstrating_hash_table():
    """Demonstrating hash table functionality"""
    print("=== Hash Table with Chaining Demonstration ===\n")

    ht = HashTable(capacity=5)

    print("1. Inserting key-value pairs:")
    test_data = [
        ("apple", 5),
        ("banana", 10),
        ("orange", 15),
        ("grape", 20),
        ("kiwi", 25),
        ("mango", 30),
        ("pear", 35)
    ]

    for key, value in test_data:
        ht.insert(key, value)
        print(f"   Inserting ({key}: {value}), load factor: {ht.load_factor():.2f}")

    print(f"\n   Final table:")
    ht.display()

    print("\n2. Searching keys:")
    search_keys = ["apple", "banana", "watermelon"]
    for key in search_keys:
        result = ht.search(key)
        if result is not None:
            print(f"   Finding '{key}': {result}")
        else:
            print(f"   '{key}' not found")

    print("\n3. Deleting keys:")
    delete_keys = ["orange", "watermelon"]
    for key in delete_keys:
        if ht.delete(key):
            print(f"   Deleting '{key}'")
        else:
            print(f"   '{key}' not found for deletion")

    print(f"\n   Table after deletions:")
    ht.display()

    print("\n4. Using bracket notation:")
    ht["pineapple"] = 40
    print(f"   Setting ht['pineapple'] = {ht['pineapple']}")
    print(f"   Checking 'mango' in ht: {'mango' in ht}")


if __name__ == "__main__":
    demonstrating_hash_table()
