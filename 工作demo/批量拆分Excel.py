import pandas as pd
import os


class ExcelSplitFromDir:

    def __init__(self, path, group_str: str,name_of_sheet:str):
        """
        按照指定规则批量拆分Excel文件,
        :param path: 文件地址
        :param group_str: 拆分依据
        :param name_of_sheet:表名
        """
        self.path = path
        self.group_str = group_str
        self.name_of_sheet = name_of_sheet

    def excel_split(self, new_path):
        df = pd.read_excel(self.path, sheet_name= self.name_of_sheet)
        grouped = df.groupby(self.group_str)
        for qd, da in grouped:
            file_name = os.path.join(new_path, qd + '.xlsx')
            da.to_excel(file_name, sheet_name=f"{qd}")


if __name__ == '__main__':
    es = ExcelSplitFromDir(
        r"C:\Users\USER\OneDrive\py_learn\pythonProject1\工作demo\Excel拆分\各销售预估需求表.xlsx", '渠道','BI取数')
    es.excel_split(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\工作demo\Excel拆分\拆分后')
