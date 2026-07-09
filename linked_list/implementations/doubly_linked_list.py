class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self, data):
        new_node = Node(data)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node
        self.length += 1
        return True
        
    def print_list(self):
        temp = self.head
        values = []
        while temp:
            values.append(str(temp.data))
            temp = temp.next
        print("->".join(values))

    def pop(self):
        pass

    def prepend(self):
        pass

    def pop_first(self):
        pass

    def get(self):
        pass

    def set(self):
        pass

    def insert(self):
        pass

    def remove(self):
        pass

my_doubly_linked_list = DoublyLinkedList(1)
my_doubly_linked_list.append(2)


print('Head:', my_doubly_linked_list.head.data)
print('Tail:', my_doubly_linked_list.tail.data)
print('Length:', my_doubly_linked_list.length, '\n')

print('Doubly Linked List:')
my_doubly_linked_list.print_list()