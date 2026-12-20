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

    def reverse_list(self, head):
        if self.head is None:
            print("List is empty")
            return 0

        current = head
        prev = None
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        return prev

    def check_palindrome(self):

        if self.head is None or self.head.next is None:
            return True

        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        first_half = self.head
        second_half = self.reverse_list(slow)

        while second_half:
            if first_half.data != second_half.data:
                return False

            first_half = first_half.next
            second_half = second_half.next

        return True


obj = LinkedList()
obj.insert_element(1)
obj.insert_element(2)
obj.insert_element(3)
obj.insert_element(2)
obj.insert_element(1)

obj.print_list()
print(obj.check_palindrome())