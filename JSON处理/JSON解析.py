import pandas as pd
import json

# 读取Excel文件并创建DataFrame
df = pd.read_excel('py小题(1).xlsx', skiprows=1, usecols=[0, 1, 2, 3, 4])
df = df.iloc[:2, ]


# 定义JSON解析函数
def json_etl(js):
    try:
        parsed_data = json.loads(js)
        t = parsed_data.items()
        pr_lst = []
        v_lst = []
        for date, products in parsed_data.items():
            for product, quantity in products.items():
                pr_lst.append(product)
                v_lst.append(quantity)
        # 存储全部的产品和数据
        result = dict({'产品': pr_lst, '数量': v_lst})
        return result
    except json.JSONDecodeError as e:
        print("JSON解析错误:", e)
        return []


df['data'] = df['json'].apply(json_etl)
print(df['data'])
df['name'] = df['data'].apply(lambda x: dict(x)['产品'])
df['values'] = df['data'].apply(lambda x: dict(x)['数量'])
print(df)
# 将列表转换为行
df = df.explode(['name', 'values'])
df.drop('data', axis=1, inplace=True)
df = df[['列1', '列2', '列3', 'json', '列5', 'name', 'values']]
df = df.drop_duplicates().reset_index(drop=True)
print(df)
