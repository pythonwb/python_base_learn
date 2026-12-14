import os
import pandas as pd


class GetFileRecursionFromDir:
    def __init__(self, path):
        self.path = path

    def get_file_list(self, dir_path=None):
        if dir_path is None:
            dir_path = self.path

        file_list = []
        if os.path.exists(dir_path):
            for f in os.listdir(dir_path):
                file_path = os.path.join(dir_path, f)           # 拼接文件路径，使用 os.path.join 方法
                if os.path.isdir(file_path):
                    file_list += self.get_file_list(file_path)
                else:
                    file_list.append(file_path)
        else:
            print(f"指定的目录{dir_path}不存在")

        return file_list

    def read_data_files(self):
        t = []
        file_list = self.get_file_list()
        for file in file_list:
            print(f"正在读取文件：{file}")
            try:
                if file.endswith('.xls') or file.endswith('.xlsx'):
                    tem_df = pd.read_excel(file)
                    t.append(tem_df)
                    df = pd.concat(t)
                    df.to_csv("D:/合并.xlsx")
                elif file.endswith('.csv'):
                    tem_df = pd.read_csv(file)
                    t.append(tem_df)
                    df = pd.concat(t)
                    df.to_csv("D:/合并.csv")
            except pd.errors.ParserError as e:
                print(f"读取文件出错：{str(e)}")
            print("读取完成\n")
        result_df = pd.concat(t)
        return result_df


if __name__ == '__main__':
    path = input("请输入文件夹路径: ")
    file_reader = GetFileRecursionFromDir(path)
    df = file_reader.read_data_files()

