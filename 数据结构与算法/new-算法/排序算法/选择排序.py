# 每一次都选择最小的值拿出来放到新的列表

def select_sort(li: list):
    lis_new = []
    for i in range(len(li)):
        # 找到列表的最小值
        min_val = min(li)
        lis_new.append(min_val)
        # 删除这一轮的最小值
        li.remove(min_val)
    return lis_new


lst = [9, 22, 7, 3, 5, 11, 8, 1, 4, 2, 6]
print(select_sort(lst))  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22]


# 此方法每次都会生成两份数据占用内存,并不推荐
# 优化版
def select_sort2(li):
    for i in range(len(li)):  # i 表示第i趟
        # 假定每一轮最小值值的位置是第一个
        min_loc = i
        for j in range(i + 1, len(li)):  # i+1 表示不用自己和自己比较,直接从下一个元素开始
            # 找到最小值
            # 把次轮循环的第一个值与后面的值进行比较
            if li[j] < li[min_loc]:
                # 把新的比较小的值的位置赋给 min_loc
                min_loc = j
        # 无序区的第i个值与最小值值做交换
        li[i], li[min_loc] = li[min_loc], li[i]
    return li


lst = [3, 4, 2, 21, 5, 11, 8, 1, 7, 2, 6]

print(select_sort2(lst))  # [1, 2, 2, 3, 4, 5, 6, 7, 8, 11, 21]

# 时间复杂度为 n^2
