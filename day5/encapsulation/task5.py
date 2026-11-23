class Stack:
    def __init__(self):
        self.__items = []

    def push(self, item):
        self.__items.append(item)

    def pop(self):
        if not self.__items:
            print("Stack is empty")
            return None
        return self.__items.pop()

    def __str__(self):
        return str(self.__items)

s = Stack()
s.push(10)
s.push(20)
s.push(30)
print(s)  # [10, 20, 30]

print("Popped:", s.pop())
print(s)  # [10, 20]