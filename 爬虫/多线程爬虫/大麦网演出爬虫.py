import os
import time
import pandas as pd
import requests
import json
from concurrent.futures import ThreadPoolExecutor
from tqdm import tqdm

# 观察发现数据包存在下面的网址,此处类似RPA的网页监听
url = 'https://search.damai.cn/searchajax.html?keyword=&cty=&ctl=&sctl=&tsg=0&st=&et=&order=1&pageSize=30&currPage=1&tn='

# 配置Header 和cookies 信息
Header = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
    'Referer': 'https://search.damai.cn/search.htm?spm=a2oeg.home.top.dcategory.217123e1rcDZnm&order=1'}
Cookies = {
    'Cookie': os.environ.get('HTTP_COOKIE', '')}


# html = requests.get(url, headers=Header).content.decode('utf-8')
# # print(html)
# # 从返回的json数据中提取出数据
# # 将str数据转为json
# json_data = json.loads(html)
# print(type(json_data))
# data = json_data['pageData']['resultData'][1:]  # 此处的机构可以在在线json格式化网站进行解析
# # print(data)
# df = pd.DataFrame(data).iloc[0:, 1:]
# print(df.columns)  #
# df.drop(subset=['couponTags'], inplace=True)
# print(df)


# 上面为单页爬取

# 接下来演示多页爬取
# 观察发现
# url = f'https://search.damai.cn/searchajax.html?keyword=&cty=&ctl=&sctl=&tsg=0&st=&et=&order=1&pageSize=30&currPage={}&tn=' # {}为变化之处

# 第一步编写一个函数爬取数据

# 编写一个装饰器用来计时

def timeit(fun):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = fun(*args, **kwargs)
        timedelt = time.time() - start_time
        print(timedelt)
        return result

    return wrapper


def get_data(url, header):
    """
        :param url: 传入的网址
        :return: 返回一个Dataframe
        """
    try:

        # 下面内容为固定的
        html = requests.get(url, headers=header).content.decode('utf-8')
        json_data = json.loads(html)
        data = json_data['pageData']['resultData'][1:]  # 此处的机构可以在在线json格式化网站进行解析
        # df = pd.DataFrame(data) 此处解析数据会导致性能过慢,打算在最后再进行解析
        return data
    except Exception as e:
        print(f"发生了错误:错误链接为:{url}: {e}")
        return []
        # print(get_data(url,Header))
        # 网页数据 合计160页


with ThreadPoolExecutor(16) as t:
    # 创建一个空列表用来承接数据
    data_lst = []
    st = time.time()
    for i in tqdm(range(1, 161)):
        url = f'https://search.damai.cn/searchajax.html?keyword=&cty=&ctl=&sctl=&tsg=0&st=&et=&order=1&pageSize=30&currPage={i}&tn='
        tmp = t.submit(get_data, url, Header).result()
        # print(tmp)
        data_lst.append(tmp)
        # 解析数据组合为df
    df =pd.concat([pd.DataFrame(data) for data in data_lst])
    print(time.time() - st)
    # print(df)
    df.to_csv('大麦演出数据.csv')
