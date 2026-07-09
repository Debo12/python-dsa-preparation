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
        while temp:
            values.append(str(temp.data))
            temp = temp.next
        print("->".join(values))

    def append(self, data):
        new_node = Node(data)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True

    def pop(self):
        if self.length == 0:
            return None
        temp = self.head        
        if self.length == 1:
            self.head = None
            self.tail = None            
            self.length -= 1
            return temp
        prev = None
        while temp.next is not None:
            prev = temp
            temp = temp.next
        self.tail = prev
        prev.next = None
        self.length -= 1
        temp.next = None
        return temp
    
    def prepend(self, data):
        new_node = Node(data)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.length += 1
        return True
    
    def pop_first(self):
        if self.length == 0:
            return None
        temp = self.head
        if self.length == 1:
            self.head = None
            self.tail = None
            self.length -= 1
            return temp
        next_node = temp.next
        self.head = next_node
        self.length -= 1
        temp.next = None
        return temp
  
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
        if index < 0 or index > self.length:
            return False
        elif index == self.length:
            return self.append(data)
        elif index == 0:
            return self.prepend(data)
        else:
            new_node = Node(data)
            get_node = self.get(index-1)
            if not get_node:
                return False               
            temp = get_node.next
            get_node.next = new_node
            new_node.next = temp
            self.length += 1
            return True
    
    def remove(self, index):
        if index<0 or index>=self.length:
             raise IndexError("Index out of range")
        if index == 0:
            return self.pop_first()
        if index == self.length-1:
            return self.pop()
        node = self.get(index-1)
        temp = node.next
        node.next = node.next.next
        temp.next = None
        self.length -= 1
        return temp
    
    def reverse(self):
        temp = self.head
        self.head = self.tail
        self.tail = temp
        next_node = temp.next
        prev_node = None
        for _ in range(self.length):
            next_node = temp.next
            temp.next = prev_node
            prev_node = temp
            temp = next_node  


ll = LinkedList(1)
ll.append(2)
ll.append(3) #1->2->3
removed_node = ll.pop() #1->2
print(f"removed data in pop method: {removed_node.data}")
ll.prepend(0) #0->1->2
removed_node = ll.pop_first() #1->2
print(f"removed data in pop first method: {removed_node.data}")
ll.append(4) #1->2->4

index=2
print(f"Linked list at index {index} is: {ll.get(index).data}")

ll.set(1, 5) #1->5->4

ll.insert(2,3) #1->5->3->4
ll.insert(1,52) #1->52->5->3->4

removed_node = ll.remove(-2) #1->52->3->4
try:
    removed_node = ll.remove(-2)
    print(f"Removed: {removed_node.data}")
except IndexError as e:
    print(e)

ll.print_list()