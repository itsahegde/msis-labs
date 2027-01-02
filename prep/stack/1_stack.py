class stack:
    def __init__(self):
        self.data = []

    def isempty(self):
        return len(self.data) == 0
    
    def sizefn(self):
        return len(self.data)
    
    def push(self, ele):
        self.data.append(ele)

    def pop(self):
        if self.isempty():
            return -1
        return self.data.pop()
    
    def peek(self):
        if self.isempty():
            return -1
        return self.data[-1]
    
    def display(self):
        return self.data

s = stack()
while True:
    print("Select an action:\n1. Push\n2. Pop\n3. Peek\n4. Size\n5. Display\n")
    inp = int(input("Select Action: \n"))
    match inp:
        case 1:
            ele = int(input("Enter element to be pushed into stack: \n"))
            s.push(ele)
        case 2:
            ele = s.pop()
            if ele == -1:
                print("Stack is empty.\n")
            else:
                print(ele)
        case 3:
            ele = s.peek()
            if ele == -1:
                print("Stack is empty.\n")
            else:
                print(ele)
        case 4:
            print(s.sizefn())
        case 5:
            print(s.display())
        case _:
            print("Unknwon input")
        
                
