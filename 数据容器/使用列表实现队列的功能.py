

# 尝试以列表构建一个队列的类

class Queue():
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def enqueue(self, item):
        return self.items.insert(0, item)

    def size(self):
        return len(self.items)

    def dequeue(self):
        return self.items.pop()


if __name__ == '__main__':
    q = Queue()
    print(q.items)  # []
    print(q.isEmpty())  # True
    q.enqueue(4)
    print(q.items)  # [4]
    q.enqueue('dog')
    q.enqueue(True)
    print(q.items)  # [True, 'dog', 4]
    print(q.size())  # 3
    q.enqueue(8.4)
    print(q.items)  # [8.4, True, 'dog', 4]
    q.dequeue()
    q.dequeue()
    q.size()  # 2
    print(q.items)  #
