from structures.node import Node

class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def recursive_print(self, node=None):
        if node is None:
            node = self.head
        if node:
            print(node.data)
            self.recursive_print(node.next)
