"""
Mövzu 1 (xətti struktur): Birtərəfli Əlaqəli Siyahı (Singly Linked List).

Hər düyün (Node) öz məlumatını və növbəti düyünə istinadı saxlayır.
Siyahının əvvəlini (head) və sonunu (tail) yadda saxladığımız üçün
əvvələ və sona əlavə etmək O(1) vaxt aparır..
"""


class Node:
    """Siyahının bir düyünü: məlumat + növbəti düyünə istinad."""

    def __init__(self, data):
        self.data = data
        self.next = None 


class LinkedList:
    """Birtərəfli əlaqəli siyahı."""

    def __init__(self):
        self.head = None   
        self.tail = None   
        self.size = 0      
    def __len__(self):
        return self.size

    def is_empty(self):
        return self.size == 0

    def prepend(self, data):    
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        if self.tail is None:      
            self.tail = new_node
        self.size += 1

    def append(self, data):
        new_node = Node(data)
        if self.tail is None:     
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node
        self.size += 1

    def find(self, data):
        current = self.head
        index = 0
        while current is not None:
            if current.data == data:
                return index
            current = current.next
            index += 1
        return -1

    def remove(self, data):
        """
        Dəyəri `data` olan İLK düyünü silir.
        Silindisə True, tapılmadısa False qaytarır. O(n)
        """
        previous = None
        current = self.head
        while current is not None:
            if current.data == data:
                if previous is None:         
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:      
                    self.tail = previous
                self.size -= 1
                return True
            previous = current
            current = current.next
        return False

    def reverse(self):
        previous = None
        current = self.head
        self.tail = self.head             
        while current is not None:
            next_node = current.next       
            current.next = previous        
            previous = current
            current = next_node
        self.head = previous

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result
