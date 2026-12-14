from collections import deque


# 模拟程序采用队列来存放所有参加游戏的人名按照传递土豆方向从队首排到队尾游戏时，
# 队首始终是持有土豆的人

# 模拟游戏开始，只需要将队首的人出队，随即再到队尾入队，算是土豆的一次传递
# 传递了num次后，将队首的人移除，不再入队如此反复，直到队列中剩余1人时游戏结束

# 解法一:利用Python自带的队列实现
def hotPotato(name_lst, num):
    queue = deque(name_lst)
    print(queue)
    while len(queue) > 1:
        for i in range(num):
            queue.append(queue.popleft())
            print(queue)
        print(queue)
        queue.popleft()
    return queue.popleft()


# 使用原始自定义的队列进行尝试

from 队列 import Queue


def hotPotato2(namelist, num):
    simqueue = Queue()
    for name in namelist:
        simqueue.enqueue(name)
    print(simqueue.items)

    while simqueue.size() > 1:
        for i in range(num):
            simqueue.enqueue(simqueue.dequeue())
            print(simqueue.items)
        simqueue.dequeue()

    return simqueue.dequeue()


if __name__ == '__main__':
    print(hotPotato2(['a', 'b', 'c', 'd', 'e', 'f'], 8))
    print(hotPotato(['a', 'b', 'c', 'd', 'e', 'f'],8))


    # hotPotato_excel(['a', 'b', 'c', 'd', 'e', 'f'], 7)
    # hotPotato2(['a', 'b', 'c','d'], 2)
