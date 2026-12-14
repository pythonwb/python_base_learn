# 创建一个归位函数
# 拿出一个数,然后对剩下的列表中的值与其比较,将比拿出的数小的放在左边,大的放在右边,类似二分法
def partition_lst(li, left, right):
    # 先拿出一个数,通常为第一个
    tmp = li[left]
    while left < right:  # 当左边的下标等于右边的下标时便结束了
        while left < right and li[right] >= tmp:  # 从右边开始找比tmp小的数
            # 如果没找到
            right -= 1  # 每一次比较right左移一个单位
        # 如果找到的数比tmp小,就退出当前循环
        li[left] = li[right]  # 把右边的值写到左边的空位上
        print(li)
        # 右边找完之后开始找左边的
        while left < right and li[left] <= tmp:  # 一直循环找到比tmp大的数就放到其右边
            left += 1
        li[right] = li[left]  # 把左边的值写到右边的空位上
        print(li)
    # 当上面两层小循环结束之后,此时的left会刚好等于right
    li[left] = tmp  # 归位x
    return left
    # return li


lst = [5, 7, 4, 6, 3, 1, 2, 9, 8]
#  对数字5进行归位,输出结果5处于列表的中间
print(partition_lst(lst, 0, 8))  # [2, 1, 4, 3, 5, 6, 7, 9, 8]


def quick_sort(li, left, right):
    if left < right:  # 递归结束条件
        mid = partition_lst(li, left, right)
        # 接下来不断进行递归处理
        quick_sort(li, left, mid - 1)  # 对左半部分进行快速排序
        quick_sort(li, mid + 1, right)  # 对右半部分进行快速排序
    return li


lst = [5, 7, 4, 6, 3, 1, 2, 9, 8]
print(quick_sort(lst, 0, len(lst) - 1))


