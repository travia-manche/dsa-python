class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_node(self, data):
        if self.head is None:
            self.head = Node(data)
            return

        current = self.head
        while current.next:
            current = current.next

        new_node = Node(data)
        current.next = new_node
        new_node.prev = current

        return

    def print_list(self):
        if self.head is None:
            return

        current = self.head
        while current:
            print(current.data, end="<-->")
            current = current.next
        print()
        return

    def reverse(self):
        if self.head is None:
            return

        if self.head.next is None:
            return

        current = self.head
        new_head = None
        while current:
            temp = current.next
            current.prev, current.next = current.next, current.prev
            new_head = current
            current = temp

        self.head = new_head
        return


obj = LinkedList()
obj.insert_node(10)
obj.insert_node(20)
obj.insert_node(30)
obj.insert_node(40)
obj.insert_node(50)
obj.print_list()

obj.reverse()
obj.print_list()
