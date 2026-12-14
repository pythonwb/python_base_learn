import polars as pl
import numpy as np

def new_col():
    # 读取本地文件
    df = pl.read_csv("./data/东京奥运会奖牌数据.csv")
    print(df.head(5))

    # note 增

    # 数据增加｜新增列（固定值）

    #
    # 采用 with_columns 给 DataFrame 增加列同样也是选择上下文。
    """
    df.with_columns(
        new_column = 表达式,  # 新增单列
        another_column = 另一表达式  # 新增多列（可选）
    )

    ：with_columns 返回新 DataFrame，原始数据不会被修改。,如果不想生成新的
    ：多列操作尽量一次性完成，减少内存复制。
    ：Polars 自动推断列类型，必要时用 .cast(pl.Float32) 强制类型。
    """
    # 1.新增固定值列
    # 新增一列 比赛地点，值为 东京
    # 添加列
    df = df.with_columns(地点=pl.lit('东京'))
    print(df)
    # 2.新增计算列,这里有几种用法都行
    # 计算全部国家平均得分
    df = df.with_columns(pl.col('总分').mean().alias('平均分')  # 使用col 和 alias 语法

                         )
    # 或者直接使用关键字赋值
    df = df.with_columns(平均分2=pl.col('总分').mean()

                         )
    print(df)
    # 新增多列数据

    df = df.with_columns(最高分=pl.col('总分').max(),
                         最低分=pl.col('总分').min(),
                         # note 条件判断生成列
                         # 评级,80以上为优秀,60以下为及格,其余为普通
                         评级=pl.when(
                             pl.col('总分') > 80)
                         .then('优秀')
                         .when(pl.col('总分') < 60)
                         .then('不合格')
                         .otherwise('普通')
                         )
    print(df)

# 查询
"""
# 只保留主板的股票
main_board_prefixes = ['600', '601', '603', '605', '000', '001', '002', '003']
# 筛选逻辑
df_filtered = df.filter(
    pl.col("stock_code").str.slice(0, 3).is_in(main_board_prefixes)
)

# 假设列名为 "stock_name"
df_filtered = df.filter(
    ~pl.col("stock_name").str.contains("ST")
)

"""


def with_columns():
    df = (
        pl.scan_csv(rf"D:\测试data\tick\tickdata\ob_code_tick_data_20250709.csv")
        .with_columns([
            pl.col("time").str.strptime(pl.Datetime, "%Y-%m-%d %H:%M:%S%.f"),
            pl.col("bidVol").str.extract_all(r"\d+").cast(pl.List(pl.Int32)),
            pl.col("askVol").str.extract_all(r"\d+").cast(pl.List(pl.Int32)),
            pl.col("lastPrice").shift(1).over("code").alias("prev_price")
        ])
    ).collect()

    df = df.with_columns(
        pl.when(pl.col("lastPrice") > pl.col("prev_price"))
        .then(pl.lit("Buy")) # 如果返回的对象为字符 # 正确写法（使用pl.lit）：  # 使用pl.lit创建字面量
        .when(pl.col("lastPrice") < pl.col("prev_price"))
        .then(pl.lit("Sell"))
        .otherwise(pl.lit("Unknow"))
        .alias("nature")
    )

    print(df)
    # 输出df
    df.write_csv(rf"D:\测试data\tick\tickdata\ob_code_tick_data_20250709_cs.csv")

if __name__ == '__main__':
    with_columns()



