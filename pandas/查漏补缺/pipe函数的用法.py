import pandas as pd

# 创建一个示例DataFrame
data = {
    'A': [1, 2, 3],
    'B': [4, 5, 6]
}
df = pd.DataFrame(data)


# 定义两个函数
def add_one(x):
    return x + 1


def multiply_by_two(x):
    return x * 2


# 使用pipe函数将两个函数串联起来
result = df.pipe(add_one).pipe(multiply_by_two)
result2 = df.pipe(lambda df_,x,y:(df['A']>x) &(df['B']<y),2,4)

print(result)
print(result2)
