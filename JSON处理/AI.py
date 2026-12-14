import json
import pandas as pd

# 打开JSON文件并读取数据
with open(r"C:\Users\USER\Desktop\返回的response.txt", 'r', encoding='utf-8') as f:
    json_data = eval(f.read())
    print(type(json_data))
    print(len(json_data))
    js=[js['body'] for js in json_data]
    print(js)
    for i in js:
        print(i['data'])


# 初始化一个空列表来存储DataFrame
lst = []

# 遍历数据中的每个聊天记录
for chat in js['data']:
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

# 打印结果DataFrame
print(df)