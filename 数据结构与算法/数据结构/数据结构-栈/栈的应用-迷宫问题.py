# 这个二维列表表示一个迷宫，其中 1 表示墙壁，0 表示可以通行的路径。
# 深度优先搜索


from 栈 import Stack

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

# print(len(maze))
# 上方坐标
# above_loc = (x1 - 1, y1)
# # 下方坐标
# under_loc = (x1 + 1, y1)
# # 左方坐标
# left_loc = (x1, y1 - 1)
# # 右方坐标
# right_loc = (x1, y1 + 1)

# 表示四个方向
direction_lst =[lambda x, y: (x + 1, y), # 上
         lambda x, y: (x - 1, y), # 下
         lambda x, y: (x, y + 1), # 右
         lambda x, y: (x, y - 1) # 左
         ]



def maze_path(x1, y1, x2, y2):
    """
    给定两组坐标找出迷宫路径,分别为起点和终点坐标
    """
    # 实例化栈
    s = Stack()
    start_index = (x1, y1)
    s.push(start_index)  # 初始起点坐标
    while not s.isEmpty():
        # 当前位置
        cur_loc = s.peek()  # 栈顶位置的坐标
        # 朝向四个方向探路(每次移动的坐标都入栈),遇到墙就返回(出栈)
        # 防止无限在两个点来回运动,要现在不能进行,下-上-下 此类操作,不走回头路
        # tmp_lst = s.items
        for dir in direction_lst:
            # 下一个位置的坐标
            next_loc = dir(cur_loc[0], cur_loc[1])
            # 如果是目的地的坐标就结束
            # print(next_loc)
            if next_loc == (x2, y2):  # 如果符号终点就表示已经找到
                s.push(next_loc)
                print(len(s.items))
                return print("找到了",s.items)
            if maze[next_loc[0]][next_loc[1]] == 0:
                # 此路可走
                s.push(next_loc)  # 入栈
                # 标记此路已经走过
                maze[next_loc[0]][next_loc[1]]=2 # "2"用于标记已经走过了
                # 不用再走其他方向
                break
        else:
            # 如果每个方向都不通,就返回,但是也要标记此处已经走过了
            maze[next_loc[0]][next_loc[1]] = 2  # "2"用于标记已经走过了
            s.pop()
    else:
        return print("没有合适的路")


if __name__ == '__main__':
    maze_path(1, 1, 8, 8)
    maze_path(1, 1, 1, 4)
