# 演示
import time
import asyncio

# note async 关键字定义协程函数
async def func():  # 此函数执行时得到的一个协程对象
    # time.sleep(3)
    print("我是一个函数")
    return '第一次测试完成'

# note await 关键字
# await + 可等待的对象(协程对象,Future,Task对象 ->IO 等待)

async  def func_test():
    print('一起研究编程啊')
    response = await asyncio.sleep(3) # 模拟IO 等待
    # note 如果出现了 await 关键字,会等待当前对象执行完成之后才会执行后续的步骤
    response2 = await func() # note  也可以加入其他协程对象 ,并获取打印的结果


    print('运行结束',response,response2)





if __name__ == '__main__':
    f =func_test()

    asyncio.run(f)

    # 或者
    asyncio.run(func_test())
    # 获取函数的返回结果
    res = asyncio.run(func())
    print(res)



