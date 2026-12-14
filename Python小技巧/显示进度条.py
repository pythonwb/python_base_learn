from tqdm import tqdm
lst=[]
# 使用tqdm 将要循环的内容进行包裹起来

for i in tqdm(range(1000000000)):
    lst.append(i)