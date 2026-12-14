from tqdm import tqdm



# # 常规写法
# for i in range(10000):
#     print(i)

# 加上进度条,在循环内容前面用tqdm 进行包裹

for i in tqdm(range(1000000000)):
    pass
    # print(i)
