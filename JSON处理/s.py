import os
import requests
import pandas as pd
import json
import requests
import base64
import json

# 设置请求地址
url = os.environ['GUANDATA_BASE_URL'].rstrip('/') + '/public-api/sign-in'

# 设置请求头，内容类型
headers = {
    "Content-Type": "application/json; charset=utf-8"
}

# 设置请求体，包括域名、登录ID和经过Base64编码的密码
# 通过环境变量配置认证信息，勿将真实账号或密码写入源码。
domain = os.environ['GUANDATA_DOMAIN']
login_id = os.environ['GUANDATA_LOGIN_ID']
password = os.environ['GUANDATA_PASSWORD_BASE64']

# 对密码进行Base64编码
# password_encoded = base64.b64encode(password.encode('utf-8')).decode('utf-8')

# 构造请求体
data = {
    "domain": domain,
    "loginId": login_id,
    "password": password
}

# 发送POST请求
response = requests.post(url, headers=headers, json=data)

# 检查响应状态码
if response.ok:
    # 解析响应内容
    response_data = response.json()
    if response_data["result"] == "ok":
        print("登录成功，已获取 Token")
        print("Token过期时间：", response_data["response"]["expireAt"])
        # 您可以将获取的Token用于后续的API请求
    else:
        print("登录失败，错误信息：", response_data["result"])
else:
    print("请求失败，状态码：", response.status_code)
response_data = response.json()
tk =response_data["response"]["token"]
print("Token 已获取")

df = pd.read_excel(r"Y:\BI取数\抖音\DOU+投流\DOU+视频分析2024-06-14_13_46.xlsx")
# 将 Timestamp 类型数据转换为字符串类型
df_str = df.applymap(str)
# column1=df.columns.tolist()[0]
# print(column1)
df_dict = df_str.to_dict(orient='records')
print(type(df_dict))
# data_json = json.dumps(df_dict, ensure_ascii=False)
data_json = df_dict

print(data_json)

url = os.environ['GUANDATA_BASE_URL'].rstrip('/') + '/public-api/upload-dataset'
header = {"Content-Type": "application/json",
          "X-Auth-Token": tk}
person_data = {
    "domain": os.environ['GUANDATA_DOMAIN'],
    "email": os.environ['GUANDATA_LOGIN_ID'],
    "password": os.environ['GUANDATA_PASSWORD_BASE64']
}
post_body = {
    "tableName": "DOU+视频分析",
    "overwriteExistingData": False,
    # "columns": [
    #     {
    #         "name": "column1",
    #         "type": "string",
    #         "isPrimaryKey": False
    #     }
    # ],
    "allColumnsSpecified": False,
    "data": data_json,
    # "data": [{"视频标题": "身份险遭败露 下 #943 #943沁爽防晒 #迎着光吧德库拉公主", "视频ID": "7379147314947951884"}],

    "displayType": "EXCEL",
    "batchFinish": False
}

response = requests.post(url, headers=header, json=post_body)

if response.status_code == 200:
    response_data = response.json()
    if response_data["result"] == "ok":
        print("数据上传成功，状态：", response_data["response"]["status"])
        print("数据集ID：", response_data["response"]["dsId"])
    else:
        print("数据上传失败，错误信息：", response_data["result"])
else:
    print("请求失败，状态码：", response.status_code)
