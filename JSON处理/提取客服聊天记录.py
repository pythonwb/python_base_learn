import pandas as pd


# 读取文件并解析数据
with open(r"C:\Users\USER\Desktop\返回的data.txt", 'r', encoding="utf-8") as f:
    data = eval(f.read())[0]
    #print(data)
    print(len(data))
    print(type(data))

# i =0
lst_df = []
for item in data:
    print(type(item))
    chats = item["chats"]
    staffName = item["staffName"]
    staffId = item["staffId"]

    for chat in chats:
        conversationId = chat["conversationId"]
        userName = chat["userName"]
        userId = chat["userId"]
        content = chat["content"]
        create_time=chat["create_time"]

        temp_df = pd.DataFrame({
            'staffName': [staffName],
            'staffId': [staffId],
            'userName': [userName],
            'userId': [userId],
            'content': [content],
            'conversationId': [conversationId],
            'create_time':[create_time]
        })

        lst_df.append(temp_df)
        # i += 1
    # print(i)

df = pd.concat(lst_df, ignore_index=True)

# 打印DataFrame
print(df)
# df.to_csv('D:\客服聊天记录.txt',encoding='utf-8',index=False)
df['staffId']=df['staffId'].astype('str')
df['conversationId']=df['conversationId'].astype('str')
df['userId']=df['userId'].astype('str')
# df['create_time']=df['create_time'].apply(lambda x:datetime.fromtimestamp(x))
# 将时间戳范围调整到合理范围内
# df['create_time'] = df['create_time'] / 1000  # 将时间戳从毫秒转换为秒
# df['create_time'] = pd.to_datetime(df['create_time'], unit='s', origin='unix', errors='coerce')


df.to_excel('D:\客服聊天记录.xlsx',index=False)
