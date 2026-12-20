class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = dict()

        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = None
        node.next = None

    def add_to_end(self, node):
        prev_node = self.tail.prev
        self.tail.prev = node
        prev_node.next = node
        node.prev = prev_node
        node.next = self.tail

    def move_to_end(self, node):
        self.remove_node(node)
        self.add_to_end(node)

    def remove_lru(self):
        lru_node = self.head.next
        self.remove_node(lru_node)
        del self.cache[lru_node.key]
        return

    def get(self, key):
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.move_to_end(node)
        return node.value

    def put(self, key, value):

        # If key exists:
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.move_to_end(node)
            return

        # New key with capacity
        if len(self.cache) >= self.capacity:
            self.remove_lru()

        new_node = Node(key, value)
        self.add_to_end(new_node)
        self.cache[key] = new_node

        return
