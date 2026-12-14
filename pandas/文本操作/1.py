import re

s = "0043_202312.csv"
result = re.split(r'_|\.', s)
print(result)
s.replace({'_':','})