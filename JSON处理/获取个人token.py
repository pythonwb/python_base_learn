import os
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