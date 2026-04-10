class node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" --> ".join(elements) + " --> None")

    # Insert at the beginning of the linked list
    def insert_at_beginning(self, data):
        new_node = node(data)
        new_node.next = self.head
        self.head = new_node

    # Append at the end
    def append(self, data):
        new_node = node(data)

        if self.is_empty():
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # Insert at a specific position (0-based index)
    def insert_at_position(self, data, position):
        if position == 0:
            self.insert_at_beginning(data)
            return

        new_node = node(data)
        current = self.head
        count = 0

        while current and count < position - 1:
            current = current.next
            count += 1
        if current is None:
            print("Position out of range")
            return

        new_node.next = current.next
        current.next = new_node

    # Searching for value
    def search(self, key):
        current = self.head
        position = 0

        while current:
            if current.data == key:
                return position
            current = current.next
            position += 1
        return -1


my_list = LinkedList()
print(my_list.is_empty())

my_list.head = node(50)
my_list.head.next = node(60)
my_list.head.next.next = node(70)

my_list.display()

my_list.insert_at_beginning(80)
my_list.display()

my_list.append(90)
my_list.display()

my_list.insert_at_position(25, 2)
my_list.display()

print(my_list.is_empty())