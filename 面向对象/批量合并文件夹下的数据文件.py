import os
import pandas as pd

class GetFileRecursionFromDir:
    def __init__(self, path):
        self.path = path

    def get_file_list(self, dir_path=None):
        # 如果未指定目录路径，则使用初始化时传入的路径
        if dir_path is None:
            dir_path = self.path

        file_list = []
        # 检查目录是否存在
        if os.path.exists(dir_path):
            # 遍历目录下的文件和子目录
            for f in os.listdir(dir_path):
                file_path = os.path.join(dir_path, f)
                # 如果是子目录，则递归获取文件列表
                if os.path.isdir(file_path):
                    file_list += self.get_file_list(file_path)
                else:
                    file_list.append(file_path)  # 如果是文件，则将文件路径添加到列表中
        else:
            print(f"指定的目录{dir_path}不存在")

        return file_list

    def read_data_files(self):
        t = []  # 用于存储读取的数据
        file_list = self.get_file_list()  # 获取目录下所有文件的路径
        for file in file_list:
            print(f"正在读取文件：{file}")
            try:
                if file.endswith('.xls') or file.endswith('.xlsx'):
                    tem_df = pd.read_excel(file)  # 读取Excel文件
                    t.append(tem_df)
                elif file.endswith('.csv'):
                    tem_df = pd.read_csv(file)  # 读取CSV文件
                    t.append(tem_df)
            except pd.errors.ParserError as e:
                print(f"读取文件出错：{str(e)}")
            print("读取完成\n")
        result_df = pd.concat(t)  # 合并所有读取的数据
        result_df.to_excel("D:/合并后的文件.xlsx", index=False)  # 保存合并后的结果到Excel文件
        print(result_df)  # 打印合并后的结果
        return result_df

if __name__ == '__main__':
    path = input("请输入文件夹路径: ")
    file_reader = GetFileRecursionFromDir(path)
    df = file_reader.read_data_files()  # 读取并合并文件中的数据
