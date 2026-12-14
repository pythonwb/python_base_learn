import time

import pandas as pd
import random
import numpy as np


# df = pd.read_excel('【数据结构与算法】2D接雨水.xlsx',usecols=[1])
# print(df)
lst1 = [3, 4, 2, 6, 5, 10, 1, 6, 9, 8, 7, 10, 5, 0, 8, 6, 9, 6, 2, 4, 7]


def trap(height):
    if not height:
        return 0
    n = len(height)
    if n < 3:
        return 0
    # 计算出左右位置的数组最大值
    left_max = [0] * n
    right_max = [0] * n
    water_trapped = 0
    left_max[0] = height[0]
    for i in range(1, n):
        if height[i] != 0:
            left_max[i] = max(left_max[i - 1], height[i])
        else:
            left_max[i] = 0
    right_max[n - 1] = height[n - 1]
    for i in range(n - 2, -1, -1):
        if height[i]!=0:
            right_max[i] = max(right_max[i + 1], height[i])
        else:
            right_max[i]=0

    # 计算雨水数量
    water_lst = []
    for i in range(n):
        # 如果当前高度为0，则不接雨水
        if height[i] == 0:
            continue
        # 当前位置可以接的雨水量为左侧和右侧最大高度的较小值与当前高度的差
        water_count = min(left_max[i], right_max[i]) - height[i]
        water_trapped += water_count
        water_lst.append(water_count)
    # print(water_lst)
    return water_trapped


if __name__ == '__main__':
    lst1 = [3, 4, 2, 6, 5, 10, 1, 6, 9, 8, 7, 10, 5, 0, 8, 6, 9, 6, 2, 4, 7]
    # start_time = time.time()
    # for _ in range(1000001):
    #     trap(lst1)
    # print(time.time()-start_time)
    print(trap(lst1))
