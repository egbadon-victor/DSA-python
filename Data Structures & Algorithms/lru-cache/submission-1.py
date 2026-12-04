class Node:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _remove(self, node: Node):
        node.prev.next, node.next.prev = node.next, node.prev
        node.prev = node.next = None
    
    def _insert(self, node: Node):
        next = self.head.next
        self.head.next = node
        node.next, node.prev = next, self.head
        next.prev = node

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, value)

        self.cache[key] = node
        self._insert(node)

        if len(self.cache) > self.capacity:
            del self.cache[self.tail.prev.key]
            self._remove(self.tail.prev)


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        self._remove(node)
        self._insert(node)

        return node.value
        