class Node():
    def __init__(self, item):
        self.item = item
        self.next = None


a = Node(1)
b = Node(2)
c = Node(3)

# 合并

a.next = b
a.next.next = c

print(a.next.item)  # 2
print(a.next.next.item)  # 3


# 链表的插入

# 头插法
# 3->2->1
def creat_linklist_head(lst):
    head = Node(lst[0])
    for element in lst[1:]:
        # 对于每一个元素都创建一个列表
        node = Node(element)
        node.next = head
        # 新的head
        head = node
    return head


# 尾插法

def creat_linklist_tail(lst):
    head = Node(lst[0])
    tail = head
    for element in lst[1:]:
        node = Node(element)
        tail.next = node
        # 更新新的尾部链表元素
        tail=node
    return head


# 遍历循环链表

def print_linklist(linklist):
    while linklist:
        print(linklist.item, end=',')
        linklist = linklist.next


lk = creat_linklist_head([1, 2, 3])
lk2 = creat_linklist_tail([1, 2, 3, 6, 8])
print(print_linklist(lk))
print(print_linklist(lk2))
