from threading import Thread


def func(name):
    for i in range(1000):
        print(name,i)



if __name__ == '__main__':
    # 创建3个线程打印名字
    thread_lst =[]
    for name in ['周杰伦','梁朝伟','周润发']:
        t=Thread(target=func,args=(name,))
        thread_lst.append(t)
    for t in thread_lst:
        t.start()







