import pandas as pd
import json

with open('文档.txt','r',encoding='utf') as f:
    data_json = f.read()
    # print(data_json)
    data=json.loads(data_json)

data_list =data['data']['d']['biz_content']['list'][1]
for x in data_list:
    print(x)

print("*"*88)
# r =[f'{x["key"]:x["value"]}' for x in data_list]

result = [f'{i["key"]}:{i["value"]}' for i in data_list['child']]

print(result)
# df=pd.DataFrame([i for i in data_list['child']])
# print(df)