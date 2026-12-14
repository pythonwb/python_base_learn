# 插入排序


def insert_sort(li):
    for i in range(1, len(li)):  # i 表示当前摸出的列表值的下标
        # 将i处的值与前面的值进行比较
        temp = li[i]  # 表示摸出的值
        j = i - 1  # j 表示i 前面的牌的下标
        while j >= 0 and li[j] > temp:  # 如果j处的值大于i处的值,就需要不断往前面挪移
            # 往前面移动一个位置
            li[j + 1] = li[j]
            j -= 1
        li[j + 1] = temp

    return li


lst = [1, 3, 4, 6, 7, 5, 9, 2]

print(insert_sort(lst)) # [1, 2, 3, 4, 5, 6, 7, 9]
