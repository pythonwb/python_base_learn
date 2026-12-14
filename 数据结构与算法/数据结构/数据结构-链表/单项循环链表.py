
# 创建一个节点类
class Node:
    def __init__(self, item):
        self.item = item
        self.next = None


# 定义一个单链表的类

class SingleLinkList:
    """
    定义一个链表节点类
    """

    def __init__(self, node=None):
        """
        构造函数，初始化节点
        参数：
        item：节点的数据项
        """
        self.head = None

    def isEmpty(self):
        return self.head == None

    # 头部插入
    def add(self, item):
        """
        在头部插入新节点
        参数：
        item：要插入的新节点的数据项
        """
        current = self.head
        node = Node(item)  # 创建新节点
        if self.isEmpty():
            self.head = node
            node.next = node

        while current.next != self.head:
            current = current.next
        # 找到尾结点之后

        node.next = self.head  # 新节点指向当前头节点
        self.head = node  # 更新头节点为新节点 node = Node(item)  # 创建新节点
        current.next = node  # 将尾节点指向新的首节点

    # 尾部插入
    def append(self, item):
        """
        在尾部插入新节点
        参数：
        item：要插入的新节点的数据项
        """
        new_node = Node(item)  # 创建新节点
        if self.isEmpty():  # 如果链表为空，将新节点设为头节点
            self.head = new_node
            new_node.next = self.head
            return
        # # 从头部开始遍历
        current = self.head
        while current.next != self.head:  # 找到尾节点
            current = current.next
        current.next = new_node  # 在尾节点后插入新节点
        new_node.next = self.head  # 将新的尾节点指向首节点

    # 在指定位置插入
    def insert(self, index, item):
        node = Node(item)
        # 判断是否是空列表
        if self.head == None:
            self.head = node
            node.next = self.head
            return
        # 处理非空情况
        previous = self.head  # # 要插入位置的前一个节点,初始为首节点
        linklst_index = 0
        # 在首位插入
        if index < 0:
            # 头插法
            self.add(item)
            return
            # 超出链表范围 ,尾部插入
        elif index >= self.size():
            self.append(item)
            return
        while linklst_index < index - 1:
            linklst_index += 1
            previous = previous.next

        # 当退出循环后就说明找到了位置
        node.next = previous.next  # 先链接要插入的节点,防止数据丢失
        # 再链接前面的节点
        previous.next = node

    # 获取链表的长度
    def size(self):
        if self.isEmpty():
            return 0
        current = self.head
        count = 1  # count计数改为1开始,因为条件终止后不会再执行: count += 1
        while current.next != self.head:
            count += 1
            current = current.next
        return count

    # 遍历链表
    def travel(self):
        current = self.head
        while current.next != self.head:
            print(current.item, end=",")
            current = current.next
        print(current.item, end=",")

    def search(self, item):

        current = self.head
        found = False
        if self.isEmpty():
            return found
        while current != None and not found:
            if current.item == item:
                found = True
            else:
                current = current.next
        if current.item == item:
            found = True
            return found
        return found

    def remove(self, item):
        """删除一个节点"""
        # 若链表为空，则直接返回
        if self.isEmpty():
            return
        # 将cur指向头节点
        cur = self.head
        pre = None
        # 若头节点的元素就是要查找的元素item
        if cur.item == item:
            # 如果链表不止一个节点
            if cur.next != self.head:
                # 先找到尾节点，将尾节点的next指向第二个节点
                while cur.next != self.head:
                    cur = cur.next
                # cur指向了尾节点
                cur.next = self.head.next # 指向原来的第二个节点
                self.head = self.head.next # 重新定义新的首节点
            else:
                # 链表只有一个节点
                self.head = None
        else:
            pre = self.head
            # 第一个节点不是要删除的
            while cur.next != self.head:
                # 找到了要删除的元素
                if cur.item == item:
                    # 删除
                    pre.next = cur.next
                    return
                else:
                    pre = cur
                    cur = cur.next
            # cur 指向尾节点
            if cur.item == item:
                # 尾部删除
                pre.next = cur.next # 此时 cur.next =self.head ,重新指向首节点


# 遍历打印列表内容
def print_linklist(linklist):
    cur = linklist.head
    while cur:
        print(cur.item, end=',')
        cur = cur.next


if __name__ == '__main__':
    ll = SingleLinkList()
    print(ll.isEmpty())
    print(ll.size())
    ll.append(1)
    print(ll.isEmpty())
    print(ll.size())
    ll.append(2)
    ll.append(3)
    ll.append(4)
    ll.append(5)
    ll.append(6)
    print(ll.isEmpty())
    print(ll.size())
    ll.add(0)
    ll.travel()
    print("*" * 89)
    ll.insert(-1, -1)
    ll.travel()
    print("*" * 89)
    print(ll.size())
    ll.insert(8, 7)
    ll.insert(0, 33)
    ll.insert(1, 34)
    ll.insert(111, 35)  # 超出链表长度插入
    ll.travel()
    ll.remove(34)
    ll.remove(35)
    print("*" * 89)
    print(ll.size())
    ll.travel()


