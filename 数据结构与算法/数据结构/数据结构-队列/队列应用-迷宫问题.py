from collections import deque

maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 1, 1, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 0, 1],
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]
# 行进的四个方向
dires = [lambda x, y: (x + 1, y),  # 下
         lambda x, y: (x - 1, y),  # 上
         lambda x, y: (x, y + 1),  # 右
         lambda x, y: (x, y - 1)  # 左
         ]


# 思路一:和使用栈的思路一致,采用深度搜索的方式
def maze_search(x1, y1, x2, y2):
    d = deque()
    d.append((x1, y1))
    print(d)
    while len(d) > 0:
        cur_node = d[0]
        for dir in dires:
            next_node = dir(cur_node[0], cur_node[1])
            if next_node == (x2, y2):
                d.appendleft(next_node)
                print(d)
                return True
            next_value = maze[next_node[0]][next_node[1]]
            if maze[next_node[0]][next_node[1]] == 0:
                d.appendleft(next_node)
                # 标记已经走过的位置
                maze[next_node[0]][next_node[1]] = 2
                break
        else:
            maze[next_node[0]][next_node[1]] = 2
            d.popleft()
        print(d)

    else:
        print("未找到路径")
    return False


# 思路二,采用广度搜索,分叉前进找到路径,从一个节点开始,寻找所有能走的节点,继续不断寻找直到找到出口

# 定义一个函数来处理全部路径的信息,提取出实际路径
def print_path(paths):
    # 由终点反推起点路径
    cur_node_path = paths[-1]
    real_path = []
    while cur_node_path[2] != -1:
        # 获取父节点的坐标
        real_path.append(cur_node_path[0:2])
        # 获取上一个父节点的路径信息
        print(len(paths))
        cur_node_path = paths[cur_node_path[2]]  # 重点在于理解这一步,这一步是为了找到上一步的位置节点
        print(cur_node_path)
    real_path.append(cur_node_path[0:2])  # 起点的位置
    real_path.reverse()
    print(len(real_path))
    for node in real_path:
        print(node)


def maze_path(x1, y1, x2, y2):
    queue = deque()
    # 初始节点的路径
    queue.append((x1, y1, -1))  # 路径记录二个信息,分别是:当前节点的坐标和起始索引(父节点所在的索引)

    paths = []  # 用于存储所有能走的节点信息(为0的点)
    while len(queue) > 0:
        # 当前节点路径为
        cur_node_path = queue.popleft()
        paths.append(cur_node_path)
        s = paths
        # 当前路径点的坐标,也是父节点
        cur_Node = (cur_node_path[0], cur_node_path[1])  # 坐标
        if cur_Node == (x2, y2):
            print("找到了")
            print(paths)
            print_path(paths)

            return True
        # 向四个方向寻找
        for dir in dires:
            next_node = dir(cur_Node[0], cur_Node[1])
            if maze[next_node[0]][next_node[1]] == 0:
                # 表示可以通行
                queue.append((next_node[0], next_node[1], len(paths ) - 1))  # len(paths)-1 表示父节点的索引
                queue
                # 标记已经走过
                maze[next_node[0]][next_node[1]] = 2
    else:
        print("未找到路径")
        return False


if __name__ == '__main__':
    maze_path(1, 1, 8, 8)
    # maze_search(1, 1, 8, 8)

    # maze_path(1, 1, 8, 7)
