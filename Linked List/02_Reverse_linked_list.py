class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_element(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def print_list(self):
        if self.head is None:
            print("List is empty")
            return
        counter = 0
        current = self.head
        while current:
            print(current.data, end="--> ")
            current = current.next
            counter += 1

        print(None)
        return

    def reverse_list(self):
        if self.head is None:
            print("List is empty")
            return 0

        current = self.head
        prev = None
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev
        return prev


obj = LinkedList()
print("Inserting elements:")
obj.insert_element(1)
obj.insert_element(2)
obj.insert_element(3)
obj.insert_element(4)
obj.insert_element(5)
obj.insert_element(6)

obj.print_list()
print("Reversing list")
obj.reverse_list()
obj.print_list()