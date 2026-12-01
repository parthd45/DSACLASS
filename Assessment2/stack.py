# ====================================
# PART 2: STACK
# ====================================

class Stack:
    def __init__(self,size):
        self.stack=[]
        self.size=size

    # Insert into Stack
    def push(self,val):
        if len(self.stack)==self.size:
            print("Stack Overflow")
        else:
            self.stack.append(val)

    # Remove top element
    def pop(self):
        if len(self.stack)==0:
            print("Stack Underflow")
        else:
            return self.stack.pop()

    # Display top element
    def peek(self):
        if len(self.stack)==0:
            print("Stack is Empty")
        else:
            return self.stack[-1]

    # Display Stack
    def display(self):
        if len(self.stack)==0:
            print("Stack is Empty")
        else:
            print(self.stack)
            
# STACK OPERATIONS

print("\n--- TREATMENT HISTORY ---")
s=Stack(5)
s.push(50)
s.push(30)
s.push(60)

print("Treatment History:")
s.display()

print("Top Patient:",s.peek())

print("Removed History Entry:",s.pop())

print("Updated History:")
s.display()