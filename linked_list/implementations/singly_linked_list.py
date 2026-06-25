# Create a new node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    # Create a linked list with a new node
    def __init__(self, data):
        new_node = Node(data)
        self.head = new_node
        self.tail = new_node
        self.length = 1
    
    def print_list(self):
        temp = self.head
        values = []
        for _ in range(self.length):
            values.append(str(temp.data))
            temp = temp.next
        print("->".join(values))

    def append(self, data):
        new_node = Node(data)
        if self.length == 0:
            self.head = new_node
        self.tail.next = new_node
        self.tail = new_node
        self.length += 1
        return True
    
    def pop(self):
        if self.length == 0:
            return None
        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            temp = self.head
            while temp.next.next is not None:
                temp = temp.next
            temp.next = None
            self.tail = temp
        self.length -= 1
    
    def prepend(self, data):
        new_node = Node(data)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        new_node.next = self.head
        self.head = new_node
        self.length += 1
        return True
    
    def pop_first(self):
        if self.length == 0:
            return None
        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            temp = self.head
            temp = temp.next
            self.head = temp
        self.length -= 1
    
    def get(self, index):
        if index<0 or index>=self.length:
            return None
        temp = self.head
        for _ in range(index):
            temp = temp.next
        return temp

    def set(self, index, data):
        node_exists = self.get(index)
        if node_exists:
            node_exists.data = data
            return True
        return False
    

    def insert(self, index, data):
        if index == self.length:
            return self.append(data)
        if index == 0:
            return self.prepend(data)
        else:
            new_node = Node(data)
            get_node = self.get(index-1)
            if get_node:
                temp = get_node.next
                get_node.next = new_node
                new_node.next = temp
                self.length += 1
                return True
            return None
    
    def remove(self, index):
        node = self.get(index-1)
        if node:
            temp = node.next
            node.next = node.next.next
            temp.next = None
            self.length -= 1
            return True
        return False

ll = LinkedList(1)
ll.append(2)
ll.append(3) #1->2->3
ll.pop() #1->2
ll.prepend(0) #0->1->2
ll.pop_first() #1->2

# index=2
# print(f"Linked list at index {index} is: {ll.get(index)}")

ll.set(1, 4)
ll.print_list() #1->4


ll.insert(2,3)
ll.print_list() #1->4->3
ll.insert(1,5)
ll.print_list() #1->5->4->3

ll.remove(2) #1->5->3
ll.print_list()