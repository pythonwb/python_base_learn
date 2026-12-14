# Series和Index都有一些字符串处理方法，可以方便地进行操作，这些方法会自动排除缺失值和NA值。可以通过str属性访问它的方法，进行操作。

# .str访问器

import pandas as pd
import numpy as np

# 原数据
s = pd.Series(['A', 'Boy', 'C', np.nan], dtype="string")
# 转为小写
s.str.lower()
'''
0       a
1     boy
2       c
3    <NA>
dtype: string
'''
df = pd.read_excel(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\pandas\team.xlsx')
# 对于非字符类型，可以先转换再使用：
# 转为object
df.Q1.astype(str).str
# 转为StringDtype
df.team.astype("string").str
df.Q1.astype(str).astype("string").str
#大多数操作也适用于df.index、df.columns索引类型：
# df.index.str.lower()
# 对表头列名进行操作

df.columns.str.lower()

# 如果对数据连续进行字符操作，则每个操作都要使用.str方法：
# 移除字符串头尾空格&小写&替换下划线
df.columns.str.lower().str.strip().str.replace(' ','_')

print(df.columns)

# 文本格式操作

s = pd.Series(['lower', 'CAPITALS', 'this is a sentence', 'SwApCaSe'])
s.str.lower() # 转为小写
s.str.upper() # 转为大写
s.str.title() # 标题格式，每个单词大写
s.str.capitalize() # 首字母大写
s.str.swapcase() # 大小写互换
s.str.casefold() # 转为小写，支持其他语言（如德语）

# 文本对齐
# 以下是文本显示方面的操作方法：
# 居中对齐，宽度为10，用'-'填充
s.str.center(10, fillchar='-')
# 左对齐
s.str.ljust(10, fillchar='-')
# 右对齐
s.str.rjust(10, fillchar='-')
# 指定宽度，填充内容对齐方式，填充内容
# 参数side可取值为left、right或both}, 默认值为left
s.str.pad(width=10, side='left', fillchar='-')
# 填充对齐
s.str.zfill(3) # 生成字符，不足3位的在前面加0
print(s)

# 计数和编码
# 字符串中指定字母的数量
s.str.count('a')
# 字符串长度
s.str.len()
# 编码
s.str.encode('utf-8')
# 解码
s.str.decode('utf-8')
# 字符串的Unicode普通格式
# form{'NFC', 'NFKC', 'NFD', 'NFKD'}
s.str.normalize('NFC')


# 格式判定
s.str.isalpha # 是否为字母
s.str.isnumeric # 是否为数字0～9
s.str.isalnum # 是否由字母或数字组成
s.str.isdigit # 是否为数字
s.str.isdecimal # 是否为小数
s.str.isspace # 是否为空格
s.str.islower # 是否小写
s.str.isupper # 是否大写
s.str.istitle # 是否标题格式