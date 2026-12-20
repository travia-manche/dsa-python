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

    def reverse_partial_linked_list(self, left, right):
        if left == right:
            return

        # Just in case the left value is 1. we will not have anything before that to point at.
        # Hence, Dummy node is created and added to have something to start with, when left = 1

        dummy = Node(0)
        dummy.next = self.head

        before = dummy

        # Reaching the point from where the reversal should start.

        for i in range(left - 1):
            before = before.next

        start = before.next
        after = start

        # Reaching the end

        for i in range(right - left + 1):
            after = after.next

        # Now assigning prev as after, so that when reversed it starting point to the last part of the linked list.
        prev = after
        current = start

        while current != after:
            new_node = current.next
            current.next = prev
            prev = current
            current = new_node

        before.next = prev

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
print("Reversing list")
obj.reverse_partial_linked_list(3, 5)
obj.print_list()
