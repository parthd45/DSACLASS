# No.	Task
# 1	Create a Stack
# 2	Insert patient tokens
# 3	Display all tokens
# 4	Remove the top token
# 5	Display the top token
# 6	Search for token 103
# 7	Count total patients
# 8	Check whether Stack is empty
# 9	Check whether Stack is full
# 10	Reverse and display Stack

class hospital:
    def __init__(self,size):
        self.stack=[]
        self.size=size

    def push(self,val):
        if len(self.stack)==self.size:
            print("Stack Overflow")
        else:
            self.stack.append(val)
            print("Stack is : ",self.stack)
    def display(self):
        if len(self.stack)==0:
            print("Stack is Overflo")
        else:
            print("Stack is :",self.stack)    

    def pop(self):
        if len(self.stack)==0: 
            print("Stack is underflow")
        else:
            print("Removed token", self.stack.pop())

    def peek(self):
        if len(self.stack)==0: 
            print("Stack is underflow")
        else:
             print("Top token : " , self.stack[-1])

    def search(self,value):
        if value in self.stack:
            print("Value found")
        else:
            print("not found")

    def count(self):
        print("Total patient: ", len(self.stack))

    def isempty(self):
        if len(self.stack)==0: 
            print("Stack is empty")
        else:
            print("Stack has elemnt")

    def isfull(self):
        if len(self.stack)==self.size: 
            print("Stack is full")
        else:
            print("Stack is not full")

    def reverse(self):
        temp=[]
        while self.stack:
            temp.append(self.stack.pop())
        self.stack=temp
        print("Reverse: ", self.stack)

s1=hospital(10)
s1.push(10)
s1.push(20)
s1.push(30)
s1.push(40)

s1.display()

s1.pop()

s1.peek()

s1.search(30)

s1.count()

s1.isempty()

s1.isfull()

s1.reverse()