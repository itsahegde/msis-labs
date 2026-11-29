"""
Single Menu-Based Program for Demonstrating Data Structure Operations
Includes: Singly Linked List, Doubly Linked List, Circular Linked List,
Stack (Array), Queue (Array), Stack (Linked List), Queue (Linked List)
Python 3
"""

# ============================================================
# 1. SINGLY LINKED LIST
# ============================================================
class SNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = SNode(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = SNode(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def insert_at_position(self, data, pos):
        if pos < 0:
            print("Invalid position.")
            return
        new_node = SNode(data)
        if pos == 0:
            new_node.next = self.head
            self.head = new_node
            return
        temp = self.head
        for _ in range(pos - 1):
            if not temp:
                print("Position out of range.")
                return
            temp = temp.next
        if not temp:
            print("Position out of range.")
            return
        new_node.next = temp.next
        temp.next = new_node

    def delete_by_value(self, value):
        if not self.head:
            print("List is empty.")
            return
        if self.head.data == value:
            self.head = self.head.next
            print(f"Deleted {value}.")
            return
        temp = self.head
        while temp.next and temp.next.data != value:
            temp = temp.next
        if temp.next:
            temp.next = temp.next.next
            print(f"Deleted {value}.")
        else:
            print(f"Value {value} not found.")

    def delete_at_position(self, pos):
        if not self.head:
            print("List is empty.")
            return
        if pos < 0:
            print("Invalid position.")
            return
        if pos == 0:
            self.head = self.head.next
            return
        temp = self.head
        for _ in range(pos - 1):
            if not temp or not temp.next:
                print("Position out of range.")
                return
            temp = temp.next
        if temp.next:
            temp.next = temp.next.next
        else:
            print("Position out of range.")

    def search(self, value):
        temp = self.head
        idx = 0
        while temp:
            if temp.data == value:
                return idx
            temp = temp.next
            idx += 1
        return -1

    def display(self):
        if not self.head:
            print("List is empty.")
            return
        temp = self.head
        elems = []
        while temp:
            elems.append(str(temp.data))
            temp = temp.next
        print(" -> ".join(elems) + " -> None")

    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        self.head = prev
        print("List reversed.")

    def length(self):
        count = 0
        temp = self.head
        while temp:
            count += 1
            temp = temp.next
        return count


# ============================================================
# 2. DOUBLY LINKED LIST
# ============================================================
class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = DNode(data)
        if self.head:
            new_node.next = self.head
            self.head.prev = new_node
        self.head = new_node

    def insert_at_end(self, data):
        new_node = DNode(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        new_node.prev = temp

    def insert_at_position(self, data, pos):
        if pos < 0:
            print("Invalid position.")
            return
        if pos == 0:
            self.insert_at_beginning(data)
            return
        new_node = DNode(data)
        temp = self.head
        for _ in range(pos - 1):
            if not temp:
                print("Position out of range.")
                return
            temp = temp.next
        if not temp:
            print("Position out of range.")
            return
        new_node.next = temp.next
        new_node.prev = temp
        if temp.next:
            temp.next.prev = new_node
        temp.next = new_node

    def delete_by_value(self, value):
        if not self.head:
            print("List is empty.")
            return
        temp = self.head
        while temp and temp.data != value:
            temp = temp.next
        if not temp:
            print(f"Value {value} not found.")
            return
        if temp.prev:
            temp.prev.next = temp.next
        else:
            self.head = temp.next
        if temp.next:
            temp.next.prev = temp.prev
        print(f"Deleted {value}.")

    def delete_at_position(self, pos):
        if not self.head:
            print("List is empty.")
            return
        if pos < 0:
            print("Invalid position.")
            return
        temp = self.head
        if pos == 0:
            self.head = temp.next
            if self.head:
                self.head.prev = None
            return
        for _ in range(pos):
            if not temp:
                print("Position out of range.")
                return
            temp = temp.next
        if not temp:
            print("Position out of range.")
            return
        if temp.prev:
            temp.prev.next = temp.next
        if temp.next:
            temp.next.prev = temp.prev

    def search(self, value):
        temp = self.head
        idx = 0
        while temp:
            if temp.data == value:
                return idx
            temp = temp.next
            idx += 1
        return -1

    def display_forward(self):
        if not self.head:
            print("List is empty.")
            return
        temp = self.head
        elems = []
        while temp:
            elems.append(str(temp.data))
            temp = temp.next
        print("None <- " + " <-> ".join(elems) + " -> None")

    def display_backward(self):
        if not self.head:
            print("List is empty.")
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        elems = []
        while temp:
            elems.append(str(temp.data))
            temp = temp.prev
        print("None <- " + " <-> ".join(elems) + " -> None")

    def length(self):
        count = 0
        temp = self.head
        while temp:
            count += 1
            temp = temp.next
        return count


# ============================================================
# 3. CIRCULAR LINKED LIST
# ============================================================
class CNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = CNode(data)
        if not self.head:
            new_node.next = new_node
            self.head = new_node
            return
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
        new_node.next = self.head
        temp.next = new_node
        self.head = new_node

    def insert_at_end(self, data):
        new_node = CNode(data)
        if not self.head:
            new_node.next = new_node
            self.head = new_node
            return
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
        temp.next = new_node
        new_node.next = self.head

    def insert_at_position(self, data, pos):
        if pos < 0:
            print("Invalid position.")
            return
        if pos == 0 or not self.head:
            self.insert_at_beginning(data)
            return
        new_node = CNode(data)
        temp = self.head
        for _ in range(pos - 1):
            temp = temp.next
            if temp == self.head:
                print("Position out of range.")
                return
        new_node.next = temp.next
        temp.next = new_node

    def delete_by_value(self, value):
        if not self.head:
            print("List is empty.")
            return
        if self.head.data == value and self.head.next == self.head:
            self.head = None
            print(f"Deleted {value}.")
            return
        if self.head.data == value:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = self.head.next
            self.head = self.head.next
            print(f"Deleted {value}.")
            return
        prev = self.head
        curr = self.head.next
        while curr != self.head:
            if curr.data == value:
                prev.next = curr.next
                print(f"Deleted {value}.")
                return
            prev = curr
            curr = curr.next
        print(f"Value {value} not found.")

    def delete_at_position(self, pos):
        if not self.head:
            print("List is empty.")
            return
        if pos < 0:
            print("Invalid position.")
            return
        if pos == 0:
            if self.head.next == self.head:
                self.head = None
                return
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = self.head.next
            self.head = self.head.next
            return
        temp = self.head
        for _ in range(pos - 1):
            temp = temp.next
            if temp == self.head:
                print("Position out of range.")
                return
        if temp.next == self.head:
            print("Position out of range.")
            return
        temp.next = temp.next.next

    def search(self, value):
        if not self.head:
            return -1
        temp = self.head
        idx = 0
        while True:
            if temp.data == value:
                return idx
            temp = temp.next
            idx += 1
            if temp == self.head:
                break
        return -1

    def display(self):
        if not self.head:
            print("List is empty.")
            return
        temp = self.head
        elems = []
        while True:
            elems.append(str(temp.data))
            temp = temp.next
            if temp == self.head:
                break
        print(" -> ".join(elems) + " -> (back to head)")

    def length(self):
        if not self.head:
            return 0
        count = 0
        temp = self.head
        while True:
            count += 1
            temp = temp.next
            if temp == self.head:
                break
        return count


# ============================================================
# 4. STACK USING ARRAY (list)
# ============================================================
class ArrayStack:
    def __init__(self):
        self.items = []

    def push(self, data):
        self.items.append(data)

    def pop(self):
        if not self.items:
            print("Stack underflow.")
            return None
        return self.items.pop()

    def peek(self):
        if not self.items:
            print("Stack is empty.")
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        if not self.items:
            print("Stack is empty.")
            return
        print("Stack (top -> bottom):", self.items[::-1])


# ============================================================
# 5. QUEUE USING ARRAY (list)
# ============================================================
class ArrayQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, data):
        self.items.append(data)

    def dequeue(self):
        if not self.items:
            print("Queue underflow.")
            return None
        return self.items.pop(0)

    def front(self):
        if not self.items:
            print("Queue is empty.")
            return None
        return self.items[0]

    def rear(self):
        if not self.items:
            print("Queue is empty.")
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        if not self.items:
            print("Queue is empty.")
            return
        print("Queue (front -> rear):", self.items)


# ============================================================
# 6. STACK USING LINKED LIST
# ============================================================
class StackNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedStack:
    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, data):
        new_node = StackNode(data)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if not self.top:
            print("Stack underflow.")
            return None
        data = self.top.data
        self.top = self.top.next
        self._size -= 1
        return data

    def peek(self):
        if not self.top:
            print("Stack is empty.")
            return None
        return self.top.data

    def is_empty(self):
        return self.top is None

    def size(self):
        return self._size

    def display(self):
        if not self.top:
            print("Stack is empty.")
            return
        temp = self.top
        elems = []
        while temp:
            elems.append(str(temp.data))
            temp = temp.next
        print("Stack (top -> bottom): " + " -> ".join(elems))


# ============================================================
# 7. QUEUE USING LINKED LIST
# ============================================================
class QueueNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    def __init__(self):
        self.front_node = None
        self.rear_node = None
        self._size = 0

    def enqueue(self, data):
        new_node = QueueNode(data)
        if self.rear_node:
            self.rear_node.next = new_node
        self.rear_node = new_node
        if not self.front_node:
            self.front_node = new_node
        self._size += 1

    def dequeue(self):
        if not self.front_node:
            print("Queue underflow.")
            return None
        data = self.front_node.data
        self.front_node = self.front_node.next
        if not self.front_node:
            self.rear_node = None
        self._size -= 1
        return data

    def front(self):
        if not self.front_node:
            print("Queue is empty.")
            return None
        return self.front_node.data

    def rear(self):
        if not self.rear_node:
            print("Queue is empty.")
            return None
        return self.rear_node.data

    def is_empty(self):
        return self.front_node is None

    def size(self):
        return self._size

    def display(self):
        if not self.front_node:
            print("Queue is empty.")
            return
        temp = self.front_node
        elems = []
        while temp:
            elems.append(str(temp.data))
            temp = temp.next
        print("Queue (front -> rear): " + " -> ".join(elems))


# ============================================================
# INPUT HELPERS
# ============================================================
def get_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return None


def get_value(prompt="Enter value: "):
    val = input(prompt).strip()
    try:
        return int(val)
    except ValueError:
        return val


# ============================================================
# MENU HANDLERS
# ============================================================
def menu_singly_linked_list():
    sll = SinglyLinkedList()
    while True:
        print("\n--- Singly Linked List ---")
        print("1. Insert at beginning")
        print("2. Insert at end")
        print("3. Insert at position")
        print("4. Delete by value")
        print("5. Delete at position")
        print("6. Search")
        print("7. Display")
        print("8. Reverse")
        print("9. Length")
        print("0. Back to main menu")
        choice = input("Choice: ").strip()
        if choice == "1":
            sll.insert_at_beginning(get_value())
        elif choice == "2":
            sll.insert_at_end(get_value())
        elif choice == "3":
            data = get_value()
            pos = get_int("Enter position (0-indexed): ")
            if pos is not None:
                sll.insert_at_position(data, pos)
        elif choice == "4":
            sll.delete_by_value(get_value())
        elif choice == "5":
            pos = get_int("Enter position (0-indexed): ")
            if pos is not None:
                sll.delete_at_position(pos)
        elif choice == "6":
            val = get_value("Enter value to search: ")
            idx = sll.search(val)
            print(f"Found at index {idx}." if idx != -1 else "Not found.")
        elif choice == "7":
            sll.display()
        elif choice == "8":
            sll.reverse()
        elif choice == "9":
            print("Length:", sll.length())
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def menu_doubly_linked_list():
    dll = DoublyLinkedList()
    while True:
        print("\n--- Doubly Linked List ---")
        print("1. Insert at beginning")
        print("2. Insert at end")
        print("3. Insert at position")
        print("4. Delete by value")
        print("5. Delete at position")
        print("6. Search")
        print("7. Display forward")
        print("8. Display backward")
        print("9. Length")
        print("0. Back to main menu")
        choice = input("Choice: ").strip()
        if choice == "1":
            dll.insert_at_beginning(get_value())
        elif choice == "2":
            dll.insert_at_end(get_value())
        elif choice == "3":
            data = get_value()
            pos = get_int("Enter position (0-indexed): ")
            if pos is not None:
                dll.insert_at_position(data, pos)
        elif choice == "4":
            dll.delete_by_value(get_value())
        elif choice == "5":
            pos = get_int("Enter position (0-indexed): ")
            if pos is not None:
                dll.delete_at_position(pos)
        elif choice == "6":
            val = get_value("Enter value to search: ")
            idx = dll.search(val)
            print(f"Found at index {idx}." if idx != -1 else "Not found.")
        elif choice == "7":
            dll.display_forward()
        elif choice == "8":
            dll.display_backward()
        elif choice == "9":
            print("Length:", dll.length())
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def menu_circular_linked_list():
    cll = CircularLinkedList()
    while True:
        print("\n--- Circular Linked List ---")
        print("1. Insert at beginning")
        print("2. Insert at end")
        print("3. Insert at position")
        print("4. Delete by value")
        print("5. Delete at position")
        print("6. Search")
        print("7. Display")
        print("8. Length")
        print("0. Back to main menu")
        choice = input("Choice: ").strip()
        if choice == "1":
            cll.insert_at_beginning(get_value())
        elif choice == "2":
            cll.insert_at_end(get_value())
        elif choice == "3":
            data = get_value()
            pos = get_int("Enter position (0-indexed): ")
            if pos is not None:
                cll.insert_at_position(data, pos)
        elif choice == "4":
            cll.delete_by_value(get_value())
        elif choice == "5":
            pos = get_int("Enter position (0-indexed): ")
            if pos is not None:
                cll.delete_at_position(pos)
        elif choice == "6":
            val = get_value("Enter value to search: ")
            idx = cll.search(val)
            print(f"Found at index {idx}." if idx != -1 else "Not found.")
        elif choice == "7":
            cll.display()
        elif choice == "8":
            print("Length:", cll.length())
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def menu_array_stack():
    st = ArrayStack()
    while True:
        print("\n--- Stack (Array) ---")
        print("1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Is empty")
        print("5. Size")
        print("6. Display")
        print("0. Back to main menu")
        choice = input("Choice: ").strip()
        if choice == "1":
            st.push(get_value())
        elif choice == "2":
            val = st.pop()
            if val is not None:
                print("Popped:", val)
        elif choice == "3":
            val = st.peek()
            if val is not None:
                print("Top:", val)
        elif choice == "4":
            print("Empty:", st.is_empty())
        elif choice == "5":
            print("Size:", st.size())
        elif choice == "6":
            st.display()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def menu_array_queue():
    q = ArrayQueue()
    while True:
        print("\n--- Queue (Array) ---")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Front")
        print("4. Rear")
        print("5. Is empty")
        print("6. Size")
        print("7. Display")
        print("0. Back to main menu")
        choice = input("Choice: ").strip()
        if choice == "1":
            q.enqueue(get_value())
        elif choice == "2":
            val = q.dequeue()
            if val is not None:
                print("Dequeued:", val)
        elif choice == "3":
            val = q.front()
            if val is not None:
                print("Front:", val)
        elif choice == "4":
            val = q.rear()
            if val is not None:
                print("Rear:", val)
        elif choice == "5":
            print("Empty:", q.is_empty())
        elif choice == "6":
            print("Size:", q.size())
        elif choice == "7":
            q.display()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def menu_linked_stack():
    st = LinkedStack()
    while True:
        print("\n--- Stack (Linked List) ---")
        print("1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Is empty")
        print("5. Size")
        print("6. Display")
        print("0. Back to main menu")
        choice = input("Choice: ").strip()
        if choice == "1":
            st.push(get_value())
        elif choice == "2":
            val = st.pop()
            if val is not None:
                print("Popped:", val)
        elif choice == "3":
            val = st.peek()
            if val is not None:
                print("Top:", val)
        elif choice == "4":
            print("Empty:", st.is_empty())
        elif choice == "5":
            print("Size:", st.size())
        elif choice == "6":
            st.display()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def menu_linked_queue():
    q = LinkedQueue()
    while True:
        print("\n--- Queue (Linked List) ---")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Front")
        print("4. Rear")
        print("5. Is empty")
        print("6. Size")
        print("7. Display")
        print("0. Back to main menu")
        choice = input("Choice: ").strip()
        if choice == "1":
            q.enqueue(get_value())
        elif choice == "2":
            val = q.dequeue()
            if val is not None:
                print("Dequeued:", val)
        elif choice == "3":
            val = q.front()
            if val is not None:
                print("Front:", val)
        elif choice == "4":
            val = q.rear()
            if val is not None:
                print("Rear:", val)
        elif choice == "5":
            print("Empty:", q.is_empty())
        elif choice == "6":
            print("Size:", q.size())
        elif choice == "7":
            q.display()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# ============================================================
# MAIN MENU
# ============================================================
def main():
    while True:
        print("\n" + "=" * 50)
        print("   DATA STRUCTURE DEMO MENU")
        print("=" * 50)
        print("1. Singly Linked List")
        print("2. Doubly Linked List")
        print("3. Circular Linked List")
        print("4. Stack (Array)")
        print("5. Queue (Array)")
        print("6. Stack (Linked List)")
        print("7. Queue (Linked List)")
        print("0. Exit")
        print("=" * 50)
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            menu_singly_linked_list()
        elif choice == "2":
            menu_doubly_linked_list()
        elif choice == "3":
            menu_circular_linked_list()
        elif choice == "4":
            menu_array_stack()
        elif choice == "5":
            menu_array_queue()
        elif choice == "6":
            menu_linked_stack()
        elif choice == "7":
            menu_linked_queue()
        elif choice == "0":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()