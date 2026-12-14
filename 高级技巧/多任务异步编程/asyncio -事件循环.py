import asyncio


"""
# 模拟一个任务列表
task_lst= ['task1', 'task2', 'task3']
# 去生成或者获取一个事件循环
loop = asyncio.get_event_loop()
# 执行任务并完成为止再退出
loop.run_until_complete('传入协程对象')

"""



async def func():
    print('hello')
    await asyncio.sleep(1)
    print('world')

result =func() # note 执行协程函数只会得到一个协程对象,并不会执行函数内部的代码逻辑
# note 如果先要执行协程对象内部的函数代码,必须将协程对象交给事件循环来处理
# 生成一个事件循环
loop =asyncio.get_event_loop()
# 传入协程对象,执行任务
loop.run_until_complete(result)

# 上面的写法已经封装为新版本的写法,但是本质上还是上面的写法
async def func2():
    print('hello')
    await asyncio.sleep(1)
    print('python')

f =func2()
asyncio.run(f)