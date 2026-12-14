import pandas as pd
import json


with open('接口数据.txt') as f:
    json_data = json.load(f)
    #print(s)

# print(json_data)
# json_str = json.dumps(json_data,ensure_ascii=False)
# print(json_str)
df = pd.json_normalize(json_data)
print(df)