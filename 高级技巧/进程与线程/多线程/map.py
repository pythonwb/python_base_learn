from concurrent.futures import  ThreadPoolExecutor






"""
所有 map 参数必须是可迭代对象
固定值参数需通过 itertools.repeat 或列表生成式转换为可迭代对象
参数长度必须一致（可通过 len(codes) 验证）
"""
def process_item(item):
    # 模拟耗时操作
    return item * 2

data = list(range(1000))

# 优化前（chunksize=1）: 线程切换1000次
with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(process_item, data, chunksize=1))


# 优化后（chunksize=250）: 仅4次分块
with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(process_item, data, chunksize=250))



# 多参数传递

def multi_arg_process(a, b, c):
    return a + b * c

args1 = [1, 2, 3]
args2 = [4, 5, 6]
args3 = [7, 8, 9]

with ThreadPoolExecutor() as executor:
    # 使用zip组合多参数
    results = executor.map(
        multi_arg_process,
        args1, args2, args3,
        chunksize=2
    )

# 超时恢复
#
def resilient_map(executor, fn, items, timeout, retries=3):
    for _ in range(retries):
        try:
            return list(executor.map(fn, items, timeout=timeout))
        except TimeoutError:
            print(f"超时重试剩余 {retries-_} 次")
    raise Exception("超出最大重试次数")

# 使用示例
with ThreadPoolExecutor() as executor:
    data = resilient_map(executor, fetch_data, codes, timeout=30)


# note 混合参数传递

def multi_arg_process(code,start,end):
    print(code,start,end)
    return {'code':code,'start':start,'end':end}


codes = ['001', '002', '003']
with ThreadPoolExecutor() as executor:
    # 使用zip组合多参数
    results = executor.map(
        lambda  param: multi_arg_process,
        codes,
        1,
        2,
        chunksize=2
    )
print(list(results))


#
from itertools import repeat


def multi_arg_process(code, start, end):
    return {'code': code, 'start': start, 'end': end}

codes = ['001', '002', '003']

with ThreadPoolExecutor() as executor:
    # 创建固定值的可迭代对象
    results = executor.map(
        multi_arg_process,
        codes,
        repeat(1),  # 生成 [1, 1, 1]
        repeat(2),  # 生成 [2, 2, 2]
        chunksize=2
    )

print(list(results))