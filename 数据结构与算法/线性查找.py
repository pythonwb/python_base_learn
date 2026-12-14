'''
查找:在一些数据元素中，通过一定的方法找出与给定关键字相同的数据元素的过程。
列表查找(线性表查找):从列表中查找指定元素
输入:列表、待查找元素
输出:元素下标 (未找到素时一般返回None或-1)
内置列表查找函数: index()
'''

# 顺序查找: 也叫线性查找，从列表第一个元素开始，顺序进行搜索，直到找到元素或搜索到列表最后一个元素为止。
# 案例演示
def linear_search(li: list, val):
    for ind, v in enumerate(li):
        #print(ind,v,val)
        if v == val:
            #print(v)
            return ind
    return None


l = list('abcde')

print(l)
linear_search(l, 'e')


