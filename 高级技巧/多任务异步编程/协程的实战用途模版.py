# 演示

import asyncio
import time


# 构造一个函数用来模拟下载
async def Download(url,s):
    print('我开始下载了',url)
    await asyncio.sleep(s)
    print('我下载完了')


async def main():
    # 假设已经有了一堆下载链接
    urls =["http://www.baidu.com","http://luoyonghao.com","http://giaofuhaoshuai.com"]
    # 需要封装任务列表,方便统一处理
    tasks =[asyncio.create_task( Download(url,3)) for url in urls] # 使用列表推导式封装
    # 用于在协程内部,所以使用await 等待
    # 统一等待人任务执行完完毕
    await asyncio.wait(tasks)


if __name__ == '__main__':
    # 执行main函数
    asyncio.run(main())
    event_loop = asyncio.get_event_loop()
    event_loop.run_until_complete(main())