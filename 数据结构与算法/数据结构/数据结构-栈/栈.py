# 自定义一个Stack的类,实现栈的相关功能
# 后进先出
# 能放能出


class Stack:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]

    def size(self):
        return len(self.items)


if __name__ == '__main__':
    # 实例化
    s = Stack()
    # 调用方法
    print(s.isEmpty())  # True
    s.push('cat')
    s.push('fish')
    s.push('dog')
    print(s.peek())  # dog
    print(s.pop())  # dog
    print(s.peek())  # fish
    print(s.size())  # 2
    s.push(True)
    print(s.pop())  # True
    print(s.pop())  # fish
    print(s.size())  # 1
    print(s.items)
