import time

import requests
import json
from concurrent.futures import ThreadPoolExecutor
import pandas as pd

url = 'http://www.xinfadi.com.cn/getPriceData.html'
Header = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36'
    ,'X-Requested-With':'XMLHttpRequest',
    'Referer':'http://www.xinfadi.com.cn/priceDetail.html'

}


# 发现返回的数据是一个json包,而且需要使用post请求获取数据
# post_data = {'limit': 10000, 'current': 2} # 获取第2页,一次性获取1000条
# post_data = {'limit': 100, 'current': 1}


def get_data(url, limit, current):
    """
    :param url: 请求的网址
    :param limit: post参数:一次性爬取多少条
    :param current: 分为多少页
    :return:
    """
    post_data = {'limit': limit, 'current': current}
    session = requests.session()
    response = session.post(url, data=post_data, headers=Header)
    html = response.text
    print(html)
    # 解析此json数据
    json_data = json.loads(html)
    data = json_data['list']
    # print(data)
    return data



if __name__ == '__main__':
    # 发现共有17569页数据,35w条
    # 创建线程池
    start_time = time.time()
    data_lst = []
    with ThreadPoolExecutor(5) as t:
        for i in range(35):
            tmp = t.submit(get_data, url, 10000, i).result()
            print(tmp)
            data_lst.append(tmp)
    print(f"耗时:{time.time() - start_time}")
    df = pd.DataFrame(data_lst)
    print(len(df))
    print(df)
