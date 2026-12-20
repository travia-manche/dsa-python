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

    def print_backward(self):
        if self.head is None:
            return

        current = self.head
        while current.next:
            current = current.next

        while current:
            print(current.data, end="<-->")
            current = current.prev
        print()
        return

    def insert_first_node(self, data):
        if self.head is None:
            self.head = Node(data)
            return

        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        return

    def insert_n_node(self, data, n):
        if self.head is None:
            return

        if n == 0:
            return

        if n == 1:
            new_node = Node(data)
            self.head.prev = new_node
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
            return

        current = self.head
        for i in range(1, n-1):
            current = current.next

        new_node = Node(data)
        new_node.prev = current
        new_node.next = current.next
        current.next = new_node
        if current.next:
            current.next.prev = new_node
        return


obj = LinkedList()
obj.insert_node(10)
obj.insert_node(20)
obj.insert_node(30)

obj.print_list()
obj.print_backward()

obj.insert_first_node(5)
obj.print_list()

obj.insert_n_node(15, 3)
obj.print_list()
