class Node:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.next = None
        self.previous = None

class LruCache:
    def __init__(self, limit: int):
        # بررسی اینکه ظرفیت کش صفر یا منفی نباشد
        if limit < 1:
            raise ValueError("Limit must be greater than 0")
            
        self.limit = limit
        self.lookup = {}
        
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.previous = self.head

    def _remove(self, node: Node):
        node.previous.next = node.next
        node.next.previous = node.previous

    def _add_to_head(self, node: Node):
        node.next = self.head.next
        node.next.previous = node
        self.head.next = node
        node.previous = self.head

    def get(self, key):
        if key not in self.lookup:
            return None
        
        node = self.lookup[key]
        self._remove(node)
        self._add_to_head(node)
        return node.value

    def set(self, key, value):
        if key in self.lookup:
            node = self.lookup[key]
            node.value = value
            self._remove(node)
            self._add_to_head(node)
        else:
            new_node = Node(key, value)
            self.lookup[key] = new_node
            self._add_to_head(new_node)
            
            if len(self.lookup) > self.limit:
                lru_node = self.tail.previous
                self._remove(lru_node)
                del self.lookup[lru_node.key]