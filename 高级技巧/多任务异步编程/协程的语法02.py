import asyncio

async def func1():
    print('func1开始执行')
    await asyncio.sleep(10)
    print('func1完成')
    return  'func1完成'

async def func2():
    print('func2开始执行')
    await asyncio.sleep(2)
    print('func2完成')
    return 'func2完成'

async def func3():
    print('func3开始执行')
    await asyncio.sleep(3)
    print('func3完成')
    return 'func3完成'

async def main():
    # 正确创建任务列表
    tasks = [
        asyncio.create_task(func1(),name='任务1'), # note 将当前创建的函数任务添加到事件循环
        asyncio.create_task(func2()),
        asyncio.create_task(func3())
    ]
    # 等待所有任务完成
    done, pending = await asyncio.wait(tasks)
    print(done)
    # 获取任务返回的结果
    res = [task.result() for task in done]


    print(res)


if __name__ == '__main__':
    # 启动事件循环
    asyncio.run(main())

    # note 虽然 func1,func2,func3是并发执行的,但是func1由于发生阻塞,线程便会进行切换,优先执行其他任务
    # func1开始执行
    # func2开始执行
    # func3开始执行
    # func2完成
    # func3完成
    # func1完成