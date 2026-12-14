import os
import base64
import json
import pandas as pd
import requests


def base64_encode(s):
    """Base64编码字符串"""
    return base64.b64encode(s.encode('utf-8')).decode('utf-8')


def create_headers(token=None):
    """创建请求头"""
    headers = {"Content-Type": "application/json; charset=utf-8"}
    if token:
        headers["X-Auth-Token"] = token
    return headers


def create_data_payload(domain, login_id, password_encoded):
    """创建数据请求体"""
    return {
        "domain": domain,
        "loginId": login_id,
        "password": password_encoded
    }


def login(url, headers, data):
    """执行登录请求"""
    response = requests.post(url, headers=headers, json=data)
    if response.ok:
        response_data = response.json()
        if response_data["result"] == "ok":
            return response_data["response"]["token"]
        else:
            print("登录失败，错误信息：", response_data["result"])
    else:
        print("请求失败，状态码：", response.status_code)
    return None


def upload_dataset(url, headers, post_body):
    """上传数据集"""
    response = requests.post(url, headers=headers, json=post_body)
    if response.status_code == 200:
        response_data = response.json()
        if response_data["result"] == "ok":
            print("数据上传成功，状态：", response_data["response"]["status"])
            print("数据集ID：", response_data["response"]["dsId"])
        else:
            print("数据上传失败，错误信息：", response_data["result"])
    else:
        print("请求失败，状态码：", response.status_code)


# 主程序
if __name__ == "__main__":
    # 设置请求地址
    base_url = os.environ['GUANDATA_BASE_URL'].rstrip('/')
    login_url = base_url + '/public-api/sign-in'
    upload_url = base_url + '/public-api/upload-dataset'

    # 设置请求头
    headers = create_headers()

    # 设置登录信息
    domain = os.environ['GUANDATA_DOMAIN']
    login_id = os.environ['GUANDATA_LOGIN_ID']
    password = os.environ['GUANDATA_PASSWORD']
    password_encoded = base64_encode(password)

    # 构造登录请求体
    login_data = create_data_payload(domain, login_id, password_encoded)

    # 登录获取Token
    token = login(login_url, headers, login_data)
    if token:
        headers = create_headers(token)  # 更新请求头包含Token

        # 读取Excel文件并转换为字典
        df = pd.read_excel(r"path_to_your_excel_file.xlsx")
        df_dict = df.to_dict(orient='records')

        # 构造上传数据集请求体
        post_body = {
            "tableName": "DOU+视频分析",
            "overwriteExistingData": False,
            "allColumnsSpecified": False,
            "data": df_dict,
            "displayType": "EXCEL",
            "batchFinish": False
        }

        # 上传数据集
        upload_dataset(upload_url, headers, post_body)