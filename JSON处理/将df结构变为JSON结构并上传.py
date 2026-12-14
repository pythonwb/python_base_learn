import pandas as pd
import requests
import os
import os.path
import chardet
from datetime import datetime

path = "Y:\BI取数\name.txt"



def check_file(path):
    if os.path.exists(path):
        print('文件存在')
    else:
        print("文件不存在")


def check_date():
    current_date = datetime.now()
    target_date = datetime(2025, 4, 20)

    if current_date < target_date:
        print("日期校验通过")
        return True
    else:
        print("已经过期")
        return False


# 调用函数并输出结果
result = check_date()
print(result)


def detect_encoding(file_path):
    with open(file_path, 'rb') as f:
        rawdata = f.read()
    result = chardet.detect(rawdata)
    return result['encoding']


def post_url():
    login_url = os.environ['GUANDATA_BASE_URL'].rstrip('/') + '/public-api/sign-in'
    # 设置请求头，内容类型
    headers = {
        "Content-Type": "application/json; charset=utf-8"
    }
    # 设置请求体，包括域名、登录ID和经过Base64编码的密码
    # 通过环境变量配置认证信息，勿将真实账号或密码写入源码。
    domain = os.environ['GUANDATA_DOMAIN']
    login_id = os.environ['GUANDATA_LOGIN_ID']
    password = os.environ['GUANDATA_PASSWORD_BASE64']

    # 构造请求体
    data = {
        "domain": domain,
        "loginId": login_id,
        "password": password
    }

    # 发送POST请求
    response = requests.post(login_url, headers=headers, json=data)

    # 检查响应状态码
    if response.ok:
        # 解析响应内容
        response_data = response.json()
        if response_data["result"] == "ok":
            print("登录成功，获取Token：")
            # print("登录成功，获取Token：", response_data["response"]["token"])
            print("Token过期时间：", response_data["response"]["expireAt"])
            # 您可以将获取的Token用于后续的API请求
        else:
            print("登录失败，错误信息：", response_data["result"])
    else:
        print("请求失败，状态码：", response.status_code)
    response_data = response.json()
    result = response_data["response"]["token"]
    return result


# 设置请求地址
def get_token():
    if check_date():
        result = post_url()
    else:
        result = None
    print("已获取授权令牌" if result else "未获取授权令牌")
    return result


# token =get_token()
def upload_dataset(file_path, table_Name):
    token = get_token()
    if token :
        file_extension = os.path.splitext(file_path)[1]
        if file_extension == '.csv':
            ed = detect_encoding(file_path)
            df = pd.read_csv(file_path, encoding=ed)
        else:
            df = pd.read_excel(file_path)
            # 将 Timestamp 类型数据转换为字符串类型
        df_str = df.applymap(str)
        # column1=df.columns.tolist()[0]
        # print(column1)
        df_dict = df_str.to_dict(orient='records')
        # print(type(df_dict))
        # data_json = json.dumps(df_dict, ensure_ascii=False)
        data_json = df_dict

        # print(data_json)

        url = os.environ['GUANDATA_BASE_URL'].rstrip('/') + '/public-api/upload-dataset'
        header = {"Content-Type": "application/json",
                  "X-Auth-Token": token,
                  "domain": os.environ['GUANDATA_DOMAIN'],
                  "email": os.environ['GUANDATA_LOGIN_ID'],
                  "password": os.environ['GUANDATA_PASSWORD_BASE64']
                  }
        post_body = {
            "tableName": table_Name,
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
            "batchFinish": True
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
    else:
        print("授权已经过期")


if __name__ == '__main__':
    # e= detect_encoding("Y:\BI取数\万相台取数\超级直播新\超级直播报表_20240418_155432.csv")
    # print(e)
    # upload_dataset("Y:\BI取数\万相台取数\超级直播新\超级直播报表_20240418_155432.csv",table_Name='超级直播报表-新-1日归因')
    upload_dataset('Y:\BI取数\抖音\DOU+投流\DOU+视频分析2024-06-14_13_46.xlsx', table_Name='DOU+视频分析')
    check_file(r"Y:\BI取数\name.txt")
