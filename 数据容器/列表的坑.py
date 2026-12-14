test_lst = ['a', 'a', 'b', 'c']
print(test_lst)
test_lst = test_lst.remove('a') # 在这一步,由于列表的操作是一种原地操作,并不会生成新的变量,此处这样赋值的本质上是把 原来列表移除'a'之后的结果(移除后为None)赋值给原来的列表,所以会为空
print(test_lst)

# 正确操作
test_lst = ['a', 'a', 'b', 'c']
test_lst.remove('a')
print(test_lst)
my_list =['橙色小胖', '小绿瓶抗油防晒', '小紫瓶抗氧化防晒']
for i in my_list:
    print(i)
    my_list.remove(i)
print(my_list)

lst = ['小紫瓶抗氧化防晒']
lst.remove('小紫瓶抗氧化防晒')
print(len(lst))