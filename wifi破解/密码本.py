import itertools
import datetime
from multiprocessing import Pool
import itertools as its
import datetime
import tqdm
import tqdm

# 记录程序运行时间


# 大小写字母 + 数字 组合
words = '0123456789qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM'
num_ber = '0123456789'
print(len(words))
all_password_p = its.product(num_ber,repeat=8)
for i,j in enumerate(all_password_p):
    if i<100:
        print(j)
    else:
        break
print(len(all_password_p))

passwords = ['EXAMPLE_PASSWORD_1', 'EXAMPLE_PASSWORD_2']
for password in passwords:
    print(password)

