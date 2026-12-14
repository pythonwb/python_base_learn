"""
分析:
    进程1.先找出每张图片背后的链接地址
    进程2.开始下载图片
    队列:实现进程之间的额信息交换
"""

from multiprocessing import Process, Queue
import requests
from lxml import etree
from concurrent.futures import ThreadPoolExecutor
from urllib import parse

Header = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36'}


def get_img_src(q):
    url = 'https://desk.zol.com.cn/meinv/2.html'
    resp = requests.get(url, Header)
    resp.encoding = 'gb2312'  # 拉到源码最上端发现要求编码为:charset=gb2312"
    re_text = resp.text
    # print(re_text)
    tree = etree.HTML(re_text)
    # 通过xpath 获取 当前界面的图片跳转链接
    href_lst = tree.xpath('//li[@class="photo-list-padding"]/a/@href')[3:-1]
    print(href_lst)
    # 获取跳转之后的真正链接
    for href in href_lst:
        print(href)
        # 拼接url
        href_url = parse.urljoin(url, href)
        print(href_url)
        # 发送请求
        child_resp = requests.get(href_url)
        child_resp.encoding = 'gb2312'
        re_text = child_resp.text
        #print(re_text)
        tree = etree.HTML(re_text)
        # print(tree)
        # 提取src
        src = tree.xpath('//div[@class="photo"]//div[@id="mouscroll"]//img[@id="bigImg"]/@src')
        #print(src)
        # 向队列之中装东西
        q.put(src)
        print(f"{src}被塞进队列")
    # 进程接受之后
    q.put('进程1结束')
        # break


def download(url):
    print('开始下载', url)
    resp = requests.get(url).content
    # 图片命名
    name = url.split('/')[-1]
    with open("./img/" + name, mode='wb') as f:  # 写入二进制文件 格式采用'wb'
        f.write(resp)
    print('下载完毕', url)


def download_img(q):
    # 当url 过多时,启用多线程下载
    with ThreadPoolExecutor(10) as t:
        # 不能遗漏url
        while 1:
            src = q.get()  # 从队列中获取信息
            if src=='进程1结束':
                break
            t.submit(download, src)


if __name__ == '__main__':
    q = Queue()
    p1 = Process(target=get_img_src, args=(q,))
    p2 = Process(target=download_img, args=(q,))
    p1.start()
    p2.start()
