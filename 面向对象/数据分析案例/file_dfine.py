"""
和文件相关的类
"""
import json

from data_dfine import Record  # 导入Record 的类
import pandas as pd


# 定义一个抽象类做顶层设计,具体实现交给子类去做
class FileRead:

    def read_data(self) -> list[Record]:
        """读到的每一条数据都转化为Record对象,将他们都封装到一个list内返回即可"""
        pass


# 定义一个读取csv的子类
class TextFileReader(FileRead):
    def __init__(self, file_path):
        self.file_path = file_path  # 定义成员变量设置文件地址

    # 复写方法
    def read_data(self) -> list[Record]:
        f = open(self.file_path, "r", encoding='UTF-8')

        record_list: list[Record] = []
        for line in f.readlines():
            line = line.strip()  # 消除每一行数据读取到的/n
            data_list = line.split(",")
            # record = Record(date=data_list[0],order_id=data_list[1],money=data_list[2],province=data_list[3])
            record = Record(data_list[0], data_list[1], data_list[2], data_list[3])
            record_list.append(record)
            # print(record_list)
        f.close()
        # print(record_list)
        return record_list


# 定义一个读取json 的子类

class JsonFileReader(FileRead):

    def __init__(self, file_path):
        self.file_path = file_path  # 定义成员变量设置文件地址

    def read_data(self) -> list[Record]:
        f = open(self.file_path, "r", encoding="UTF-8")

        record_list: list[Record] = []
        for line in f.readlines():
            data_dict = json.loads(line)
            record = Record(data_dict['date'], data_dict['order_id'], int(data_dict['money']), data_dict['province'])
            record_list.append(record)
        f.close()
        return record_list



if __name__ == '__main__':
    txt_read = TextFileReader("C:/Users/USER/OneDrive/py_learn/资料/第13章资料/2011年1月销售数据.txt")
    list1 = txt_read.read_data()
    json_read = JsonFileReader("C:/Users/USER/OneDrive/py_learn/资料/第13章资料/2011年2月销售数据JSON.txt")
    list2 = json_read.read_data()
    # df = pd.read_csv("C:/Users/USER/OneDrive/py_learn/资料/第13章资料/2011年1月销售数据.txt")
    # print(df)
    # for i in list1:
    #     print(i)

    for j in list2:
        print(j)
