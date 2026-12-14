import json
import pandas as pd

# 打开JSON文件并读取数据
with open('返回的JSON对象.txt', 'r', encoding='utf-8') as f:
    json_data = json.load(f)

# 初始化一个空列表来存储DataFrame
lst = []

# 遍历数据中的每个聊天记录
for chat in json_data['data']:
    # 过滤出需要的字段
    chat_filtered = {
        'staffName': chat.get('staffName', ''),
        'staffId': chat.get('staffId', ''),
        'userName': [message.get('userName', '') for message in chat.get('chats', [])],
        'userId': [message.get('userId', '') for message in chat.get('chats', [])],
        'content': [message.get('content', '') for message in chat.get('chats', [])],
        'conversationId': [message.get('conversationId', '') for message in chat.get('chats', [])],
        'create_time': [message.get('create_time', '') for message in chat.get('chats', [])]
    }

    # 将过滤后的数据转换为DataFrame并添加到列表中
    tmp_df = pd.DataFrame(chat_filtered)
    lst.append(tmp_df)

# 使用concat合并所有DataFrame到一个DataFrame中
df = pd.concat(lst, ignore_index=True)
# 数据类型转换
df['staffId'] = df['staffId'].astype(str)
df['conversationId'] = df['conversationId'].astype(str)

df['create_time']=pd.to_datetime(df['create_time']/1000,unit='s')
df['userId'] = df['userId'].astype(str)
df.rename(columns={'staffName':'客服昵称','staffId':'客服ID','userName':'用户昵称','userId':'用户ID','content':'会话内容','conversationId':'会话ID','create_time':'会话时间'},inplace=True)

df.to_excel(r'D:\客服聊天记录-new2.xlsx', index=False)
print(df)