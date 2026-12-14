import json

import pandas as pd

# 读取JSON文件
with open('测试.json', 'r', encoding='utf-8') as file:
    data = json.load(file)
    print(type(data))
    print(data)

# 观察发现数据存在于data对应的value
tmp_data = data['data']
df = pd.DataFrame(tmp_data)
# print(df)

# 使用
