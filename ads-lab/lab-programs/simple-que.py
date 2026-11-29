class Queue:
    def __init__(self):
        """Initialize an empty queue"""
        self.items = []
    
    def is_empty(self):
        """Check if queue is empty"""
        return len(self.items) == 0
    
    def enqueue(self, item):
        """Add an item to the rear of the queue"""
        self.items.append(item)
    
    def dequeue(self):
        """Remove and return the front item from the queue"""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self.items.pop(0)   # removes from front
    
    def front(self):
        """Return the front item without removing it"""
        if self.is_empty():
            raise IndexError("front from empty queue")
        return self.items[0]
    
    def rear(self):
        """Return the rear item without removing it"""
        if self.is_empty():
            raise IndexError("rear from empty queue")
        return self.items[-1]
    
    def size(self):
        """Return the number of items in the queue"""
        return len(self.items)
    
    def __str__(self):
        return str(self.items)


# Example usage
if __name__ == "__main__":
    q = Queue()
    
    # Enqueue operations
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    print("Queue after enqueues:", q)      # [10, 20, 30]
    
    # Front and rear
    print("Front:", q.front())             # 10
    print("Rear:", q.rear())               # 30
    
    # Dequeue operations
    print("Dequeued:", q.dequeue())        # 10
    print("Dequeued:", q.dequeue())        # 20
    print("Queue after dequeues:", q)      # [30]
    
    # Size & empty check
    print("Size:", q.size())               # 1
    print("Is empty:", q.is_empty())       # False
    
    q.dequeue()
    print("Is empty after removing all:", q.is_empty())  # True