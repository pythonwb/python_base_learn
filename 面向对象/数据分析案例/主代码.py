"""
面向对象编程,数据分析案例,主要代码逻辑
实现步骤:
1.设计一个类可以完成数据的封装
2.设计一个抽象类,定义文件读取相关功能,并使用子类实现具体功能
3.读取文件,生产数据对象
4.进行数据需求的逻辑计算
5.可视化呈现
"""
from file_dfine import TextFileReader, JsonFileReader
from data_dfine import Record

txt_read = TextFileReader("C:/Users/USER/OneDrive/py_learn/资料/第13章资料/2011年1月销售数据.txt")
json_read = JsonFileReader("C:/Users/USER/OneDrive/py_learn/资料/第13章资料/2011年2月销售数据JSON.txt")

Jan_data: list[Record] = txt_read.read_data()
Feb_data: list[Record] = json_read.read_data()
# 将2个月的数据合并成为一个list
all_data: list[Record] = Jan_data + Feb_data

# 开始进行数据计算
record_dict = {}
for record in all_data:
    if record.date in record_dict.keys():
        # 如果当前日期的在此字典中就对该日期的销售额进行累加
        record_dict[record.date] +=int( record.money)
    else:
        # 新增一个日期的key
        record_dict[record.date] = int(record.money)
print(record_dict)

import pandas as pd
# print(record_dict.items())

df = pd.DataFrame(record_dict.items(),columns=['日期','销售额'])

print(df)
