class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        if self.head is None:
            self.head = Node(data)
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = Node(data)

    def print_list(self):
        if self.head is None:
            return

        current = self.head
        visited = set()
        while current:
            if current in visited:
                print("Cycle Detected !!")
                return
            visited.add(current)
            print(current.data, end="-->")
            current = current.next

        print(None)

    def find_middle(self):
        if self.head is None:
            return None

        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow.data

    def find_cycle(self):
        if self.head is None:
            return False
        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False

    def find_cycle_start(self):
        if self.head is None:
            return False

        if self.head.next == self.head:
            return self.head.data

        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                break

        slow = self.head
        while slow != fast:
            slow = slow.next
            fast = fast.next

        return slow.data

    def delete_n_node_from_end(self, node):
        if node is None:
            return
        if self.head == node:
            return

        slow = self.head
        fast = self.head

        for i in range(node):
            if fast.next:
                fast = fast.next
            else:
                raise "Value error!!"

        while fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        return


obj = LinkedList()
obj.append(1)
obj.append(2)
obj.append(3)
obj.append(4)
obj.append(5)
obj.append(6)
obj.append(7)

obj.print_list()

# node1 = obj.head
# node2 = node1.next
# node3 = node2.next
# node4 = node3.next
# node5 = node4.next
# node5.next = node2

# print(obj.find_cycle())
# print(obj.find_cycle_start())

obj.delete_n_node_from_end(4)
obj.print_list()
