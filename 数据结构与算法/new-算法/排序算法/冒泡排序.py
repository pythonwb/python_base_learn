'''
冒泡排序(Bubble Sort)
列表每两个相邻的数，如果前面比后面大，则交换这两个数
一趟排序完成后，则无序区减少一个数，有序区增加一个数。
'''


def bubble_sort(li: list) -> list:
    for i in range(len(li) - 1):
        # 无序区列表的长度为
        long = len(li) - i - 1
        for j in range(long):
            if li[j] > li[j + 1]:  # 此处决定了是降序还是升序排列
                # 互换位置
                li[j], li[j + 1] = li[j + 1], li[j]

    return li


lst = [1, 10, 5, 7, 2, 8, 4, 3, 9, 6]

print(bubble_sort(lst))  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 时间复杂度为:n^2

# 冒泡排序改进版,对于已经有顺序的快不用重复排重复比较
print('*' * 88)


def bubble_sort2(li: list) -> list:
    for i in range(len(li) - 1):
        exchange = False
        # 无序区列表的长度为
        long = len(li) - i - 1
        for j in range(long):
            if li[j] > li[j + 1]:  # 此处决定了是降序还是升序排列
                # 互换位置
                li[j], li[j + 1] = li[j + 1], li[j]
                # 交换后
                exchange = True
        print(li)
            # 判断是否发生了交换
        if not exchange:
            return li   # 未发生交换就表示,剩下的已经是有序的


lst = [8, 5, 6,  9, 7,1, 2, 3, 4]
bubble_sort2(lst)
# [5, 6, 8, 7, 1, 2, 3, 4, 9]
# [5, 6, 7, 1, 2, 3, 4, 8, 9]
# [5, 6, 1, 2, 3, 4, 7, 8, 9]
# [5, 1, 2, 3, 4, 6, 7, 8, 9]
# [1, 2, 3, 4, 5, 6, 7, 8, 9]
# [1, 2, 3, 4, 5, 6, 7, 8, 9]

