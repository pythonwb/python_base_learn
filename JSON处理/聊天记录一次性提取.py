import time

import numpy as np
import pandas as pd
from datetime import datetime

# 读取文件并解析数据
with open(r"Y:\BI取数\客服\聊天对话记录\抖音\本地写入\全部data.txt", 'r', encoding="utf-8") as f:
    all_data = eval(f.read())
    print(len(all_data))

# 创建空DataFrame
# df = pd.DataFrame()
lst_df = []


# 处理数据
def etl_page_data(page_data_lst: list) -> pd.DataFrame:
    try:
        lst_df = []
        for item in page_data_lst:
            print(f'item的长度为{len(item)},数据类型为:{type(item)}')
            if str(type(item)) == "<class 'dict'>":
                print(item)

            for chat in item:
                if str(type(chat)) != "<class 'str'>":
                    print("chat", len(chat), type(chat))
                    # print(chat["chats"])
                    chats = chat["chats"]
                    for mes in chats:
                        # print(f'当前客服为:{mes["staffName"]}')
                        # if mes["staffName"]=='-':
                        #     # print(mes)
                        #     # print("*" * 88)
                        #     # print(chat)
                        #  发现后面的无法提取到客服信息 只能利用前面的 chart 进行提取
                        staffName = chat["staffName"]
                        staffId = chat["staffId"]
                        print(f'当前客服为:{staffName}')
                        # print(mes.keys())
                        # print("mes", type(mes), len(mes))
                        # print(mes)
                        conversationId = mes["conversationId"]
                        userName = mes["userName"]
                        userId = mes["userId"]
                        content = mes["content"]
                        create_time = mes["create_time"]
                        # staffName = mes["staffName"]
                        # staffId = mes["staffId"]
                        # print("*" * 88)

                        temp_df = pd.DataFrame({
                            'staffName': [staffName],
                            'staffId': [staffId],
                            'userName': [userName],
                            'userId': [userId],
                            'content': [content],
                            'conversationId': [conversationId],
                            'create_time': [create_time]
                        })
                        if not temp_df.empty:
                            lst_df.append(temp_df)

            # print("*" * 88)
        df = pd.concat(lst_df)
        print(len(lst_df))
        # print(df)
        print('处理成功')
        return df
    except Exception as e:
        print(f'发生了错误-错误原因为:{e}')


df_lst = []

for index, page_data in enumerate(all_data):
    df = etl_page_data(page_data)
    df_lst.append(df)
res = pd.concat(df_lst)
df=res
df = res.dropna(subset=['content'])
# 数据类型转换
df['staffId'] = df['staffId'].astype(str)
df['conversationId'] = df['conversationId'].astype(str)
# df = df.replace({'staffId':{'0':np.nan},'staffName':{'-':np.nan}})
# df=df.fillna(method='bfill')
df['create_time']=pd.to_datetime(df['create_time']/1000,unit='s')
df['userId'] = df['userId'].astype(str)

print(df)
# df.to_excel(r'D:\客服聊天记录-new2.xlsx', index=False)
