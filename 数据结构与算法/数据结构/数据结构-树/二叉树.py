# 定义一个节点的类

class Node:
    def __init__(self, item):
        self.element = item
        self.lchild = None
        self.rchild = None


class Tree:
    def __init__(self):
        self.root = None

    # 添加节点
    def add(self, item):
        node = Node(item)
        # 判断根节点是否为None
        if self.root is None:
            self.root = node
        # 定义一个队列
        else:
            queue = [self.root]
            while queue:
                current = queue.pop(0)  # 出队

                if current.lchild is None:  # 判断左子节点是否为空
                    current.lchild = node
                    return
                elif current.rchild is None:
                    current.rchild = node
                    return
                else:

                    queue.append(current.lchild)  # 将不为空的节点添加入队等待下一次判断
                    queue.append(current.rchild)

    # 广度优先遍历
    def breadth_travel(self):
        """广度遍历"""
        if self.root is None:
            return

        queue = [self.root]
        while queue:

            current = queue.pop(0)
            print(current.element, end=",")

            if current.lchild is not None:
                queue.append(current.lchild)

            if current.rchild is not None:
                queue.append(current.rchild)

    # 先序遍历
    def pre_order(self, node):
        """ """
        if node is None:
            return
        print(node.element, end=",")
        self.pre_order(node.lchild)
        self.pre_order(node.rchild)

    # 中序遍历
    def in_order(self, node):
        if node is None:
            return
        self.in_order(node.lchild)
        print(node.element, end=",")
        self.in_order(node.rchild)

    # 后序遍历

    def post_order(self, node):
        if node is None:
            return
        self.post_order(node.lchild)
        self.post_order(node.rchild)
        print(node.element, end=",")


"""
先序遍历(根-左-右):0,1,3,7,8,4,9,2,5,6,

中序遍历(左-根-右): 7,3,8,1,9,4,0,5,2,6,

后序遍历(左-右-根): 7,8,3,9,4,1,5,6,2,0,
"""

# 通过排序结果反推出树
# 推理前置条件一定要有中序存在,先通过其他排序确定根所在,再通过中序确定左右节点的方向
# 例如 先序和中序,先通过先序找到第一个根0,然后再看0 在中序的位置,在0左边的就是左方向,在0 右边的就是右方向的节点


if __name__ == '__main__':
    tree = Tree()
    tree.add(0)
    tree.add(1)
    tree.add(2)
    tree.add(3)
    tree.add(4)
    tree.add(5)
    tree.add(6)
    tree.add(7)
    tree.add(8)
    tree.add(9)
    tree.breadth_travel()
    print("\n")
    tree.pre_order(tree.root)
    print("\n")
    tree.in_order(tree.root)
    print("\n")
    tree.post_order(tree.root)
