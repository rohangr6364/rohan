class Stack:
    def __init__(self):
        self.item=[]

    def isEmpty(self):
        return self.item==[]

    def push(self,item):
        self.item.append(item)
        print(item)

    def pop(self):
        return self.item.pop()

    def peek(self):
        return self.item[-1]

    def size(self):
        return len(self.item)

s = Stack()
print(s.isEmpty())
print("push")
s.push(10)
s.push(11)
s.push(12)
s.push(13)
s.push(14)
s.push(15)

print("peek",s.peek())
print("pop")
print(s.pop())
print(s.pop())
print("size")
print(s.size())