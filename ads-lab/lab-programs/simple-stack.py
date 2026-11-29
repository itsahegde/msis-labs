class Stack:
    def __init__(self):
        """Initialize an empty stack"""
        self.items = []
    
    def is_empty(self):
        """Check if stack is empty"""
        return len(self.items) == 0
    
    def push(self, item):
        """Add an item to the top of the stack"""
        self.items.append(item)
    
    def pop(self):
        """Remove and return the top item from the stack"""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()
    
    def peek(self):
        """Return the top item without removing it"""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]
    
    def size(self):
        """Return the number of items in the stack"""
        return len(self.items)
    
    def __str__(self):
        """String representation of the stack"""
        return str(self.items)


# Example usage
if __name__ == "__main__":
    stack = Stack()
    
    # Push operations
    stack.push(10)
    stack.push(20)
    stack.push(30)
    print("Stack after pushes:", stack)  # [10, 20, 30]
    
    # Peek operation
    print("Top element:", stack.peek())  # 30
    
    # Pop operations
    print("Popped:", stack.pop())        # 30
    print("Popped:", stack.pop())        # 20
    print("Stack after pops:", stack)    # [10]
    
    # Check size and empty
    print("Size:", stack.size())         # 1
    print("Is empty:", stack.is_empty()) # False
    
    stack.pop()
    print("Is empty after popping all:", stack.is_empty())  # True