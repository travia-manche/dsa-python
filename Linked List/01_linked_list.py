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

    def search_element(self, data):
        if self.head is None:
            print("List is empty")
            return

        counter = 0
        current = self.head
        while current.next is not None:
            if current.data == data:
                print("Found at index: ", counter)
                return
            current = current.next
            counter += 1

        print("Element Not found")

    def insert_in_head(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        else:
            new_node.next = self.head
            self.head = new_node
            return

    def insert_in_a_position(self, data, index):
        if index == 0:
            self.insert_in_head(data)
            return
        current = self.head
        for i in range(index-1):
            current = current.next

        new_node = Node(data)
        new_node.next = current.next
        current.next = new_node
        return

    def delete_element(self, data):
        if self.head is None:
            return

        if self.head.data == data:
            self.head = self.head.next
            return

        previous = None
        current = self.head
        while current.next and current.data != data:
            previous = current
            current = current.next

        if previous:
            previous.next = current.next
            return

    def delete_last_node(self):
        if self.head is None:
            return

        current = self.head
        previous = None
        while current.next:
            previous = current
            current = current.next
        previous.next = None
        return


obj = LinkedList()
print("Inserting elements:")
obj.insert_element(1)
obj.insert_element(2)
obj.insert_element(3)
obj.insert_element(4)
obj.insert_element(5)
obj.insert_element(6)
obj.print_list()
# obj.search_element(4)
print("Inserting element in head")
obj.insert_in_head(0)
obj.print_list()
print("Inserting element in position")
obj.insert_in_a_position(3.5, 4)
obj.print_list()
print("Deleting element in position")
obj.delete_element(3.5)
obj.print_list()
print("Deleting last node")
obj.delete_last_node()
obj.print_list()