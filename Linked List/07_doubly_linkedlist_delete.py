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

    def delete_node(self, data):
        if self.head is None:
            return

        current = self.head
        while current:
            if current.data == data:
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                if current.next:
                    current.next.prev = current.prev

                current.prev = None
                current.next = None
                return

            current = current.next

        return

    def delete_last_node(self):
        if self.head is None:
            return
        current = self.head
        while current.next:
            current = current.next

        current.prev.next = current.next
        return

    def delete_node_ref(self, node):
        if node is None:
            return

        current = self.head
        for i in range(1, node):
            current = current.next

        current.prev.next = current.next
        current.next.prev = current.prev
        return


obj = LinkedList()
obj.insert_node(10)
obj.insert_node(20)
obj.insert_node(30)
obj.insert_node(40)
obj.insert_node(50)
obj.print_list()

# obj.delete_node(30)
# obj.delete_last_node()
obj.delete_node_ref(3)
obj.print_list()
