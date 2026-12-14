import pandas as pd

# 生成数据
# 索引
index_arrays = [[1, 1, 2, 2], ['男', '女', '男', '女']]
# 列名
columns_arrays = [['2019', '2019', '2020', '2020'],
                  ['上半年', '下半年', '上半年', '下半年', ]]
# 索引转换为多层
index = pd.MultiIndex.from_arrays(arrays=index_arrays, names=['班级', '性别'])
# 列名转换为多层
columns = pd.MultiIndex.from_arrays(arrays=columns_arrays, names=['年份', '学期'])

# 应用到DataFrame中
df = pd.DataFrame([(88, 99, 88, 99), (77, 88, 97, 98),
                   (67, 89, 54, 78), (34, 67, 89, 54)],
                  columns=columns, index=index)
print(df)
'''
年份    2019     2020    
学期     上半年 下半年  上半年 下半年
班级 性别                  
1  男    88  99   88  99
   女    77  88   97  98
2  男    67  89   54  78
   女    34  67   89  54
'''

# 查看多层索引的信息
# 查看行索引的信息
print(df.index)
'''
MultiIndex([(1, '男'),
            (1, '女'),
            (2, '男'),
            (2, '女')],
           names=['班级', '性别'])
'''
# 查看列索引的信息
print(df.columns)
'''
MultiIndex([('2019', '上半年'),
            ('2019', '下半年'),
            ('2020', '上半年'),
            ('2020', '下半年')],
           names=['年份', '学期'])

'''
# 查看索引的层级数

# 查看行层级数

print(df.index.nlevels)  # 2

# 查看行的层级
print(df.index.levels)  # [[1, 2], ['女', '男']]

# 查看列层级数
print(df.columns.nlevels)  # 2

# 查看列的层级
print(df.columns.levels)  # [['2019', '2020'], ['上半年', '下半年']]

# 筛选之后的层级
print(df[['2019', '2020']].index.levels)  # [[1, 2], ['女', '男']]

# note 获取索引内容,.get_level_values()方法可以获取指定层级的内容

# 获取第二层索引的内容
print(df.index.get_level_values(1))  # Index(['男', '女', '男', '女'], dtype='object', name='性别')

print(df.columns.get_level_values(1))  # Index(['上半年', '下半年', '上半年', '下半年'], dtype='object', name='学期')
# 获取第1层索引的内容
print(df.columns.get_level_values(0))   # Index(['2019', '2019', '2020', '2020'], dtype='object', name='年份')

# 按照索引名称获取索引内容
print(df.index.get_level_values('班级')) # Index([1, 1, 2, 2], dtype='int64', name='班级')

# note 多层索引的排序
# 使用索引名进行排序
df.sort_values(by=['性别',('2020','下半年')])
'''
年份    2019     2020    
学期     上半年 下半年  上半年 下半年
班级 性别                  
2  女    34  67   89  54
1  女    77  88   97  98
2  男    67  89   54  78
1  男    88  99   88  99
'''
# 等级顺序互换
df.index.reorder_levels([1,0])
'''
MultiIndex([('男', 1),
            ('女', 1),
            ('男', 2),
            ('女', 2)],
           names=['性别', '班级'])

'''
print(df)
# 使用索引名可进行排序，可以指定具体的列
df.sort_values(by=['性别', ('2020','下半年')])
df.index.reorder_levels([1,0]) # 等级顺序，互换
idx.set_codes([1, 1, 0, 0], level='foo') # 设置顺序
df.index.sortlevel(level=0, ascending=True) # 按指定级别排序
df.index.reindex(df.index[::-1]) # 更换顺序，或者指定一个顺序
#  其他操作
df.index.to_numpy() # 生成一个笛卡儿积的元组对序列
# array([(1, '男'), (1, '女'), (2, '男'), (2, '女')], dtype=object)
df.index.remove_unused_levels() # 返回没有使用的层级
# note 交换索引
df.swaplevel(0, 2) # 交换索引
df.to_frame() # 转为DataFrame
idx.set_levels(['a', 'b'], level='bar') # 设置新的索引内容
idx.set_levels([['a', 'b', 'c'], [1, 2, 3, 4]], level=[0, 1])
idx.to_flat_index() # 转为元组对序列
df.index.droplevel(0) # 删除指定等级
df.index.get_locs((2, '女'))  # 返回索引的位置
