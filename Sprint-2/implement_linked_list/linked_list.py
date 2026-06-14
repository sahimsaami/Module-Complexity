class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.previous = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def push_head(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.previous = new_node
            self.head = new_node
        return new_node

    def pop_tail(self):
        if not self.tail:
            return None
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.previous
            self.tail.next = None
        return removed_value

    def remove(self, handle):
        if not handle:
            return

        if handle == self.head:
            self.head = handle.next
            if self.head:
                self.head.previous = None
            else:
                self.tail = None
        elif handle == self.tail:
            self.tail = handle.previous
            if self.tail:
                self.tail.next = None
            else:
                self.head = None
        else:
            handle.previous.next = handle.next
            handle.next.previous = handle.previous

        handle.next = None
        handle.previous = None