# 定义双向节点

class Node():
    def __init__(self, item):
        """双向节点"""
        self.item = item
        self.next = None
        self.prev = None


class DoubleLinkList():
    """双链表"""

    def __init__(self, node=None):
        self.head = node

    # 判断是否为空
    def isEmpty(self):
        return self.head == None

    # 判断链表的长度
    def length(self):
        if self.head == None:
            return 0
        current = self.head
        count = 0
        while current != None:
            count += 1
            current = current.next
        return count

    # 遍历链表
    def travel(self):
        current = self.head
        while current != None:
            print(current.item, end=" ")
            current = current.next

    # 头部增加
    def add(self, item):
        """头部插入元素"""
        node = Node(item)
        if self.isEmpty():
            # 如果是空链表，将_head指向node
            self.head = node
        else:
            # 将node的next指向_head的头节点
            node.next = self.head
            # 将_head的头节点的prev指向node
            self.head.prev = node
            # 将_head 指向node
            self.head = node

    # 尾插法

    def append(self, item):
        # 是否为空链表
        if self.head == None:
            return self.add(item)
        node = Node(item)
        current = self.head
        while current.next != None:
            current = current.next
        current.next = node
        node.prev = current

    # 删除元素
    def remove(self, item):
        """删除一个节点"""
        # 判断是否为空
        if self.isEmpty():
            return
        current = self.head
        pre = self.prev
        # 位于首节点
        if current.item == item:
            # 如果不只有一个节点
            if current.next != None:
                current.next.prev=None  # 直接把第二个节点替换为首节点
                self.head=current.next
                return
            else:
                # 只有一个节点
                self.head = None

        while current != None:

            if current.item == item:
                # 将cur的前一个节点的next指向cur的后一个节点

                current.prev.next = current.next

                # 将cur的后一个节点的prev指向cur的前一个节点

                current.next.prev = current.prev

                break

            current = current.next

    # 在指定位置插入
    def insert(self, pos, item): # 教程写法
        """在指定位置添加节点"""
        if pos <= 0:
            self.add(item)
        elif pos > (self.length()-1):
            self.append(item)
        else:
            node = Node(item)
            cur = self.head
            count = 0
            # 移动到指定位置的前一个位置
            while count < (pos-1):
                count += 1
                cur = cur.next
            # 将node的prev指向cur
            node.prev = cur
            # 将node的next指向cur的下一个节点
            node.next = cur.next
            # 将cur的下一个节点的prev指向node
            cur.next.prev = node
            # 将cur的next指向node
            cur.next = node


if __name__ == '__main__':
    dl = DoubleLinkList()
    print(dl.isEmpty())
    dl.append(2)
    dl.add(1)
    print(dl.isEmpty())
    dl.add(0)
    dl.travel()
    print(dl.length())
    dl.travel()
    print('*' * 88, end="\n")
    dl.append(3)
    dl.append(4)
    dl.travel()
    # 删除首节点元素
    dl.remove(0)
    print('*' * 88, end="\n")
    dl.travel()
    # 删除中间节点元素
    dl.remove(2)
    dl.remove(4)
    print('*' * 88, end="\n")
    dl.travel() # 1 3
    print('*' * 88, end="\n")
    dl.insert(1,2)

    dl.travel()
    print('*' * 88, end="\n")
    dl.insert(4, 6)
    dl.insert(3, 5)
    dl.insert(3,4)
    dl.travel()
