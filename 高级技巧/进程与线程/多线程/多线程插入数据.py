import os
import pandas as pd
import time
from pymysql import connect
from concurrent.futures import ThreadPoolExecutor
from sqlalchemy import create_engine
from tqdm import tqdm
import threading
from threading import Thread

# 建立数据库链接
conn = connect(
    host='localhost',  # IP地址,此处为本地
    port=3306,  # 端口号
    user='root',
    password=os.environ['DB_PASSWORD'],
    database='gyl'  # 数据库名称
)
# engine = create_engine('mysql+pymysql://USER:PASSWORD@localhost:3306/example_db')  # 的数据库连接信息
engine = create_engine(os.environ['DATABASE_URL'], pool_size=20, max_overflow=10)



# 创建一个函数用来批量插入传入的df数据
def insert_table(df: pd.DataFrame, table_name):
    try:
        df.to_sql(table_name, con=engine, if_exists='append', index=False)
    except Exception as e:
        print(f"插入数据时发生错误,错误信息为{e}")


if __name__ == '__main__':
    print("主进程开启")

    # 使用pandas读取本地数据
    df = pd.read_csv('../ODS_旺店通_单品销售日汇总.csv', dtype=str)
    # 扩大数据进行测试
    df_lst=[]
    for i in range(101):
        s=df.copy()
        df_lst.append(s)

    df=pd.concat(df_lst)
    print(len(df))
    print(df.columns)

    # 根据df的长度进行多线程插入数据，每次插入1000条数据
    chunk = 1500000
    # 对df进行分割
    chunk_lst = [df.iloc[i:i + chunk] for i in range(0, len(df), chunk)]

    # 创建线程池来并发插入数据
    start_time = time.time()
    # 方法一
    # 提交一个可调用对象（这里是insert_table函数）到线程池中执行。
    # 这个方法会返回一个Future对象，代表了提交的任务在未来的某个时刻会返回一个结果。
    # with ThreadPoolExecutor(max_workers=20) as executor:  # 设置线程池最大工作线程数为5
    #     futures = [executor.submit(insert_table, item, '单品销售日汇总') for item in
    #                tqdm(chunk_lst, desc="Inserting data")]
    # 方法二:
    Thread_lst = []
    for i in chunk_lst:
        t=Thread(target=insert_table,args=(i,'单品销售日汇总'))
        Thread_lst.append(t)

    for it in tqdm(Thread_lst):
        it.start()

    # 等待所有线程执行完毕
    # for future in futures:
    #     f = future.result()
    #     print(f)

    print(f"所有数据插入完毕,用时{time.time() - start_time}")
    # 所有数据插入完毕,用时10.028857946395874
    '''
    这两种方法分别使用了`concurrent.futures.ThreadPoolExecutor`和`threading.Thread`来实现多线程并发插入数据。让我们来分析一下它们的不同之处以及性能优劣。

1. `concurrent.futures.ThreadPoolExecutor`方法：
   - 使用`ThreadPoolExecutor`可以方便地创建线程池，并且通过`submit`方法提交任务，非常适合处理大量的并发任务。
   - 通过设置`max_workers`参数，可以灵活地控制线程池中工作线程的数量，从而优化并发性能。
   - 线程池的管理由`ThreadPoolExecutor`自动处理，包括线程的创建、调度和回收，简化了线程管理的复杂性。

2. `threading.Thread`方法：
   - 使用`threading.Thread`需要手动创建和管理线程，包括线程的启动、执行和结束，相对繁琐一些。
   - 需要手动控制并发线程的数量，以避免创建过多线程导致系统资源耗尽。
   - 对于大量并发任务，手动管理线程可能会导致代码复杂度增加，同时也容易出现线程管理上的问题。

性能比较：
- 在大多数情况下，使用`concurrent.futures.ThreadPoolExecutor`会比手动管理线程更加高效和方便。线程池的管理和调度由`ThreadPoolExecutor`自动处理，可以更好地利用系统资源，避免线程过多导致资源竞争和性能下降的问题。
- 另外，`ThreadPoolExecutor`还提供了更多的控制选项，例如超时处理、异常处理等，使得并发编程更加灵活和可靠。

综上所述，一般情况下推荐使用`concurrent.futures.ThreadPoolExecutor`来实现多线程并发任务，它更加高效、方便，并且提供了更多的控制选项。希望这个解析能够帮助你理解两种方法的不同之处以及性能优劣。如果还有其他问题，欢迎继续提问。
    '''