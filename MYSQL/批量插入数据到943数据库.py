import os
import pymysql as pl

Connect = pl.Connect(
    host=os.environ.get('DB_HOST', 'localhost'),
    port=3307,
    user='root',
    password=os.environ['DB_PASSWORD'],
    database='943_BI'
)
print(Connect.get_server_info())

curous = Connect.cursor()


def sql_execute(table_name, data_lst: list):
    """
    插入数据到指定表格
    :param table_name: 表格名称
    :param data_lst: 二维列表，每个子列表代表一条数据记录
    :return: None
    """

    try:
        curous.execute(f'show full columns from {table_name}')
        table_info = curous.fetchall()

        columns = [i[0] for i in table_info][1:]
        print(columns)
        placeholders = ', '.join(['%s'] * len(columns))
        columns_str = ', '.join(columns)
        for data in data_lst:
            # 将日期时间字符串转换为正确的格式
            sql = f"INSERT INTO {table_name} ({columns_str}) VALUES ({placeholders})"
            curous.execute(sql, data)

        Connect.commit()

    except Exception as e:
        Connect.rollback()
        print(e)


da=[
    ['943官方旗舰店', '美容护肤/美体/精油', '121', '2024-09-02', '2024-09-03 18:39:49'],
    ['943官方旗舰店', '美容护肤/美体/精油--面部护理套装', '56', '2024-09-02', '2024-09-03 18:39:49'],
    ['943官方旗舰店', '美容护肤/美体/精油--防晒（新）', '21', '2024-09-02', '2024-09-03 18:39:49'],
    ['943官方旗舰店', '美容护肤/美体/精油--眼部护理（新）--眼霜', '34', '2024-09-02', '2024-09-03 18:39:49']
]

if __name__ == '__main__':
    sql_execute('StoreRanking', da)
