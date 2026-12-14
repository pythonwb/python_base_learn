# 向下调整函数的实现

def sift(li, low, high):
    """

    :param li: 传入的列表
    :param low: 根节点的位置
    :param high: 最后一个元素的位置
    :return:
    """
    i = low  # i 最开始指向根节点
    j = 2 * i + 1  # j 开始是左孩子
    tmp = li[low]  # 把堆顶的值存起来
    while j <= high:  # 只要j的位置还有数
        # 要取出左右子节点的最大值
        if j + 1 <= high and li[j + 1] > li[j]:  # 如果右边的值大于左边的值, j+1<=high 是为了保证右孩子还存在,不是空
            j = j + 1  # j指向右孩子,取右边的值,这时候便要切换分支
        # 对 取出的值和tmp堆顶的值进行比较
        if li[j] > tmp:
            li[i] = li[j]
            # 此时 i 位置处空了出来
            # 原来的j 变成了i,向下看一层
            i = j  # 向下看一层,产生了新的i
            j = 2 * i + 1
        else:  # tmp更大
            li[i] = tmp  # 把tmp放到某一级领导(子节点)的位置上
            break
    else:
        li[i] = tmp  # 把tmp放到叶子节点上 ,此时已经到最后一个叶子节点了

        print(li)
    return li


lst = [9, 6, 7, 8, 5, 4, 3, 2, 1]
print(sift(lst, 0, len(lst) - 1))

# 下面为临时内容
# 打印内存地址
print(id(lst))
c = 0


def count_1(number: int):
    c = 0
    for i in range(1, number + 1):
        if str(i).__contains__('1'):
            for j in range(0, len(str(i))):
                # print(str(i)[j])
                if str(i)[j] == '1':
                    c += 1
                    # print(i, c)
    return c


# print(count_1(1))

# s='111321'
# print(s.count('1',0,len(s)))
def count_2(number: int):
    c = 0
    for i in range(1, number + 1):
        c += str(i).count('1', 0, len(str(i)))

    return c


print(count_2(100))
