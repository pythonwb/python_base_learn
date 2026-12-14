# 任务较多时我们不能一次性创造一万个线程,电脑性能不支持,此时需要引入线程管理

from concurrent.futures import ThreadPoolExecutor
import time


# def func(name):
#     # 要执行的任务
#     for i in range(10):
#         print(name,i)
#
#
#
# if __name__ == '__main__':
#     # 创建10个线程池
#     with ThreadPoolExecutor(10) as t:
#         # 创建100个任务
#         for i in range(100):
#             # 提交线程
#             t.submit(func,f'周杰伦{i}')
#             t.submit(func,f'刘德华{i}')
#             t.submit(func,f'周润发{i}')

#  假如线程池需要接收返回值

def func2(name,long):
    time.sleep(long)
    print('我是',name)
    return name


def fn(res):
    print(res.result())


"""
ThreadPoolExecutor.map(
    fn,             # 要执行的函数
    *iterables,     # 函数参数的可迭代对象（可多个）
    timeout=None,   # 单个任务超时时间（秒）
    chunksize=1     # 任务分块大小（优化性能关键参数）
)
"""

if __name__ == '__main__':
    with ThreadPoolExecutor(3) as t:
        # t.submit(func2, '周杰伦',2).add_done_callback(fn) # add_done_callback 用于获取执行之后获取的返回结果
        # t.submit(func2, '刘德华',1).add_done_callback(fn)
        # t.submit(func2, '王力宏',3).add_done_callback(fn)

        # t.submit().add_done_callback() 返回即执行callback 函数
        # call back 执行的顺序会和任务调度的顺序不一致,是混乱的
        # note 那么如何改善上述出现的现象呢?
        result = t.map(func2,['周杰伦','刘德华','王力宏'],[2,1,3])
        for r in result:
            print(r)
        # map 的返回值是一个生成器,返回的内容和任务分法的顺序是一致的
