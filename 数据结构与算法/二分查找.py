'''
二分查找:又叫折半查找，从有序列表的初始候选区li[0:n]开始，通过对待查找的值与候选区中间值的比较，可以使候选区减少一半。
'''
import time

# 案例
lst = [i for i in range(1, 10)]  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# 从上述list中查找元素3
ob = 3


def binary_search(li, val):
    left = 0
    right = len(li) - 1
    while left <= right:  # 说明中间区域(候选区)还存在值
        mid = (left + right) // 2
        # 对mid处的值进行分类讨论
        if li[mid] == val:
            return mid
        elif li[mid] > val:  # 待查找的值在mid左边
            right = mid - 1

        else:  # 待查找的值在mid右边
            left = mid + 1
    else:
        print('目标值不在此列表中')
        return None


print(binary_search(lst, 6))


# 对按循序查找和二分法查找进行性能比较测试
# 定一个一个装饰器函数
def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        ret = func(*args, **kwargs)
        print(f"耗时:{time.time() - start_time}")
        return ret

    return wrapper


@timer
def binary_search(li, val):
    left = 0
    right = len(li) - 1
    while left <= right:  # 说明中间区域(候选区)还存在值
        mid = (left + right) // 2
        # 对mid处的值进行分类讨论
        if li[mid] == val:
            return mid
        elif li[mid] > val:  # 待查找的值在mid左边
            right = mid - 1

        else:  # 待查找的值在mid右边
            left = mid + 1
    else:
        print('目标值不在此列表中')
        return None


@timer
def linear_search(li: list, val):
    for ind, v in enumerate(li):
        # print(ind,v,val)
        if v == val:
            # print(v)
            return ind
    return None


lst_test = range(1, 1000000000)

print(binary_search(lst_test, 500000000)) # 耗时:0.0 ,499999999

print(linear_search(lst_test, 500000000))# 耗时:12.521705389022827 ,499999999

# 我们对比可以发现数据量越大时,二分法的优势越大,遥遥领先线性查找