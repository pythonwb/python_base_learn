import time

import pandas as pd
from datetime import datetime

# 读取文件并解析数据
with open(r"C:\Users\USER\Desktop\全部data.txt", 'r', encoding="utf-8") as f:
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
            if str(type(item))=="<class 'dict'>":
                print(item)
            # tmp_df= pd.DataFrame(item,index=['staffName','staffId','userName','userId','content','conversationId','create_time'])
            #
            # for chat in item:
            #     if str(type(chat)) != "<class 'str'>":
            #         print("chat", len(chat), type(chat))
            #         # print(chat["chats"])
            #         chats = chat["chats"]
            #         for mes in chats:
            #             # print("mes", type(mes), len(mes))
            #             # print(mes)
            #             conversationId = mes["conversationId"]
            #             userName = mes["userName"]
            #             userId = mes["userId"]
            #             content = mes["content"]
            #             create_time = mes["create_time"]
            #             staffName = mes["staffName"]
            #             staffId = mes["staffId"]
            #             # print("*" * 88)
            #
            #             temp_df = pd.DataFrame({
            #                 'staffName': [staffName],
            #                 'staffId': [staffId],
            #                 'userName': [userName],
            #                 'userId': [userId],
            #                 'content': [content],
            #                 'conversationId': [conversationId],
            #                 'create_time': [create_time]
            #             })
            #             if not temp_df.empty:
            #                 lst_df.append(temp_df)
            # # print("*" * 88)
        # df = pd.concat(lst_df)
        # print(len(lst_df))
        # print(df)
        print('处理成功')
        return None
    except Exception as e:
        print(f'发生了错误-错误原因为:{e}')


# df_lst = []
#
for index, page_data in enumerate(all_data):
    df = etl_page_data(page_data)

# res = pd.concat(df_lst)
#
# df = res
# # 数据类型转换
# df['staffId'] = df['staffId'].astype(str)
# df['conversationId'] = df['conversationId'].astype(str)
# df['userId'] = df['userId'].astype(str)
# print(df)
# # 将DataFrame保存为Excel文件
# # df.to_excel(r'D:\客服聊天记录-new.xlsx', index=False)
