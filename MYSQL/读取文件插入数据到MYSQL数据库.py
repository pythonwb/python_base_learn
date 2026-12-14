import os
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(os.environ['DATABASE_URL'], connect_args={'password': os.environ['DB_PASSWORD']})
def get_field_mapping(table_name):
    query = f"SHOW FULL COLUMNS FROM {table_name}"
    df_columns = pd.read_sql(query, con=engine)
    # print(df_columns)

    field_mapping = {}
    for index, row in df_columns.iterrows():
        field_mapping[row['Comment']] = row['Field']

    return field_mapping


def insert_data(file_path, table_name):
    if file_path.endswith('.csv'):
        df = pd.read_csv(file_path)
    elif file_path.endswith('.xlsx'):
        df = pd.read_excel(file_path)
    else:
        print("Unsupported file format. Please provide a CSV file (.csv) or Excel file (.xlsx).")
        return

    field_mapping = get_field_mapping(table_name)

    try:
        df.rename(columns=field_mapping, inplace=True)
        df.to_sql(name=table_name, con=engine, if_exists='append', index=False)
        print("Data written successfully to table:", table_name)
    except Exception as e:
        print("Error writing data to MySQL table:", e)


# # 输入文件地址和表名
# file_path = r"C:\Users\USER\Downloads\2024-08-22 00_00_00~2024-08-28 23_59_59-媒体(小红书)-角色(品牌)-星任务BP-商单链路店铺数据效果下载.csv"  # CSV文件地址
# # file_path = "path/to/your/file.xlsx"  # Excel文件地址
# table_name = "MediaPerformanceData"  # 数据库中的表名

# 连接MySQL数据库


# 调用函数将数据写入到MySQL数据库
if __name__ == '__main__':
   # fiile_map=get_field_mapping("MediaPerformanceData")
   # print(fiile_map)
   file_path = r"C:\Users\USER\Downloads\2024-08-22 00_00_00~2024-08-28 23_59_59-媒体(小红书)-角色(品牌)-星任务BP-商单链路店铺数据效果下载.csv"  # CSV文件地址
   # file_path = "path/to/your/file.xlsx"  # Excel文件地址
   table_name = "MediaPerformanceData"  # 数据库中的表名
   insert_data(file_path, table_name)
