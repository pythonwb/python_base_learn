"""
链表实现:节点Node
链表实现的最基本元素是节点Node
每个节点至少要包含2个信息:数据项本身，以及指向下一个节点的引用信息
注意next为None的意义是没有下一个节点了，这个很重要


链表实现:无序表UnorderedList
可以采用链接节点的方式构建数据集来实现无序表
链表的第一个和最后一个节点最重要
如果想访问到链表中的所有节点，就必须从第一个节点开始沿着链接遍历下去


"""

"""
链表为无序表
所以无序表必须要有对第一个节点的引用信息!
设立一个属性head，保存对第一个节点的引用
空表的head为None
随着数据项的加入，无序表的head始终指向链条中的第一个节点
注意!无序表mylist对象本身并不包含数据项(数据项在节点中)
其中包含的head只是对首个节点Node的引用判断空表的isEmpty()很容易实现
return self.head == None
"""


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
        node = Node(item)  # 创建新节点
        node.next = self.head  # 新节点指向当前头节点
        self.head = node  # 更新头节点为新节点

    # 尾部插入
    def append(self, item):
        """
        在尾部插入新节点
        参数：
        item：要插入的新节点的数据项
        """
        new_node = Node(item)  # 创建新节点
        if self.head is None:  # 如果链表为空，将新节点设为头节点
            self.head = new_node
            return
        current = self.head  # 从头部开始遍历
        while current.next:  # 找到尾节点
            current = current.next
        current.next = new_node  # 在尾节点后插入新节点

    # 在指定位置插入
    def insert(self, index, item):
        node = Node(item)
        # 判断是否是空列表
        if self.head == None:
            self.head = node
            return
        previous = self.head  # # 要插入位置的前一个节点,初始为首节点
        linklst_index = 0
        # 在首位插入
        if index < 0:
            # 下面的内容可以使用add方法替代
            node.next = previous
            self.head = node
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
            print(current.item, end=",")
            current = current.next

    def search(self, item):
        current = self.head
        found = False
        while current != None and not found:
            if current.item == item:
                found = True
            else:
                current = current.next
        return found

    def remove(self, item):
        current = self.head
        previous = None
        found = False
        while not found:
            if current.item == item:
                found = True
            else:
                previous = current
                current = current.next
        if previous == None:  # 要删除的节点位于首位
            self.head = current.next
        else:
            previous.next = current.next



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
    print("*" * 89)
    print(ll.size())
    ll.travel()
