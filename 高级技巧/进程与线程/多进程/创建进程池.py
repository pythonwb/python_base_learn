from multiprocessing import Pool
import os, time

star_time = time.time()

"""
进程池的原理是:
创建一个进程池，并设置进程池中最大的进程数量。
假设进程池中最大的进程数为3，现在有10个任务需要执行，那么进程池一次可以执行3个任务，4次即可完成全部任务的执行。
创建进程池的语法结构
进程池对象=Pool(N)
"""
'''
方法名                                 功能描述                                             
apply_async(func,args,kwargs)       使用非阻塞方式调用函数func
apply(func,args,kwargs)             使用阻塞方式调用函数func
close()                             关闭进程池，不再接收新任务
terminate()                         不管任务是否完成，立即终止
join()                              阻塞主进程，必须在terminate0或close0之后使用
'''


# 编写函数
def task(name):
    print(f"子进程的pid是{os.getpid()},执行的任务为{name}")
    time.sleep(1)



if __name__ == '__main__':
    print('开始执行主进程')
    # 创建进程池,设置最大进程数为3,这会让程序以3个进程为一组同时进行
    p = Pool(3)

    for i in range(10):
        # 以非阻塞的方式执行
        # p.apply_async(func=task, args=(i,))
        # 阻塞的方式执行,会导致执行时间变长
        p.apply(func=task, args=(i,))

    p.close()
    p.join()  # 阻塞主进程让子进程执行完毕再执行主进程
    end_time = time.time()
    print(f"所有子进程执行完毕,主进程执行结束,执行时长为{end_time - star_time}")
