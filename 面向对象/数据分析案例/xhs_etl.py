import pandas as pd
import numpy as np
import os
import datetime
date_time_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# 定义一个类去处理小红书excel文件的ETL数据清洗
class Xhs_etl:
    def __init__(self,file_path):
        self.file_path = file_path
        #self.sheet_name = sheet_name

# 处理df文件
    def xhs_etl_分日总消耗(self, sheet_name, save_path):
        """
        :param sheet_name: 读取的sheet_name
        :param save_path: 保存的路径
        :return:
        """
        sheet_name = sheet_name
        df = pd.read_excel(self.file_path, sheet_name=sheet_name, skiprows=132, skipfooter=1, usecols=range(12))

        df['时间戳'] = date_time_stamp
        df.rename_axis('序号', inplace=True)
        # 将时间转化为标准的日期
        # print(df['时间'].dtypes)
        df['时间'] = pd.to_datetime(df.时间, format='%Y-%m-%d')
        print(os.path.join(save_path, f'{sheet_name}.xlsx'))
        save_file_path = os.path.join(save_path, f'{sheet_name}.xlsx')
        return df.to_excel(save_file_path, index=False)


    def xhs_etl_种草数据总计(self,sheet_name,save_path):
        """
        :param sheet_name: 读取的sheet_name
        :param save_path: 保存的路径
        :return:
        """
        sheet_name = sheet_name
        df = pd.read_excel(self.file_path,sheet_name = sheet_name,skiprows=829,skipfooter=1,usecols=range(12))
        df['载体'] = '种草'
        df['时间戳'] = date_time_stamp
        df.rename_axis('序号', inplace=True)
        # 将时间转化为标准的日期
        # print(df['时间'].dtypes)
        df['时间'] = pd.to_datetime(df.时间, format='%Y-%m-%d')
        print(os.path.join(save_path,f'{sheet_name}.xlsx'))
        save_file_path =os.path.join(save_path,f'{sheet_name}.xlsx')
        return df.to_excel(save_file_path,index=False)

    def xhs_etl_种草搜索总计(self, sheet_name, save_path):
        """
        :param sheet_name: 读取的sheet_name
        :param save_path: 保存的路径
        :return:
        """
        sheet_name = sheet_name
        df = pd.read_excel(self.file_path, sheet_name=sheet_name, skiprows=465, skipfooter=1, usecols=range(10))
        print(df)
        df['载体'] = '种草搜索'
        df['时间戳'] = date_time_stamp
        df.rename_axis('序号', inplace=True)
        # 将时间转化为标准的日期
        # print(df['时间'].dtypes)
        df['时间'] = pd.to_datetime(df.时间, format='%Y-%m-%d')
        print(os.path.join(save_path, f'{sheet_name}.xlsx'))
        save_file_path = os.path.join(save_path, f'{sheet_name}.xlsx')
        return df.to_excel(save_file_path,index=False)


    def xhs_etl_种草分品数据汇总(self, sheet_name, save_path):
        """
        :param sheet_name: 读取的sheet_name
        :param save_path: 保存的路径
        :return:
        """
        sheet_name = sheet_name
        df = pd.read_excel(self.file_path, sheet_name=sheet_name, skiprows=763,skipfooter=1,usecols=range(13,25))

        print(df)
        print(df.columns)
        df['时间戳'] = date_time_stamp
        df.rename_axis('序号', inplace=True)
        # 将时间转化为标准的日期
        # print(df['时间'].dtypes)
        df['时间'] = pd.to_datetime(df.时间, format='%Y-%m-%d')
        print(os.path.join(save_path, f'{sheet_name}.xlsx'))
        save_file_path = os.path.join(save_path, f'{sheet_name}.xlsx')
        return df.to_excel(save_file_path,index=False)

    def xhs_etl_种草搜索分品数据(self, sheet_name, save_path):
        """
        :param sheet_name: 读取的sheet_name
        :param save_path: 保存的路径
        :return:
        """
        sheet_name = sheet_name
        df = pd.read_excel(self.file_path, sheet_name=sheet_name, skiprows=187,skipfooter=1,usecols=range(0,11))

        print(df)
        print(df.columns)
        df['时间戳'] = date_time_stamp
        df.rename_axis('序号', inplace=True)
        # 将时间转化为标准的日期
        # print(df['时间'].dtypes)
        df['时间'] = pd.to_datetime(df.时间, format='%Y-%m-%d')
        print(os.path.join(save_path, f'{sheet_name}.xlsx'))
        save_file_path = os.path.join(save_path, f'{sheet_name}.xlsx')
        return df.to_excel(save_file_path,index=False)






if __name__ == '__main__':
    file_path = r"C:\Users\USER\OneDrive\py_learn\943&日弘小红书日报.xlsx"
    xhs1=Xhs_etl(file_path)
    xhs1.xhs_etl_分日总消耗(sheet_name='分日总消耗', save_path='Y:\BI取数\投放\小红书')
    xhs1.xhs_etl_种草数据总计(sheet_name='种草数据总计',save_path='Y:\BI取数\投放\小红书')
    xhs1.xhs_etl_种草搜索总计(sheet_name='种草搜索总计',save_path='Y:\BI取数\投放\小红书')
    xhs1.xhs_etl_种草分品数据汇总(sheet_name='种草分品数据汇总',save_path='Y:\BI取数\投放\小红书')
    xhs1.xhs_etl_种草搜索分品数据(sheet_name='种草搜索分品数据',save_path='Y:\BI取数\投放\小红书')
