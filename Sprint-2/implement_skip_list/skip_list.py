import random

class SkipNode:
    def __init__(self, value=None, levels=1):
        self.value = value
        self.forward = [None] * levels

class SkipList:
    def __init__(self, max_level=16):
        self.max_level = max_level
        self.head = SkipNode(value=None, levels=self.max_level)
        self.level = 1

    def _random_level(self) -> int:
        lvl = 1
        while random.random() < 0.5 and lvl < self.max_level:
            lvl += 1
        return lvl

    def __contains__(self, value) -> bool:  # تغییر نام به متد جادویی پایتون برای پشتیبانی از کلمه in
        current = self.head
        
        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].value < value:
                current = current.forward[i]
                
        current = current.forward[0]
        return current is not None and current.value == value

    def insert(self, value):
        update = [None] * self.max_level
        current = self.head

        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].value < value:
                current = current.forward[i]
            update[i] = current

        new_level = self._random_level()

        if new_level > self.level:
            for i in range(self.level, new_level):
                update[i] = self.head
            self.level = new_level

        new_node = SkipNode(value, new_level)
        for i in range(new_level):
            new_node.forward[i] = update[i].forward[i]
            update[i].forward[i] = new_node

    def to_list(self) -> list:
        result = []
        current = self.head.forward[0]
        while current:
            result.append(current.value)
            current = current.forward[0]
        return result