f1 = open("C:/Users/USER/OneDrive/py_learn/pythonProject1/Bill.txt","r",encoding="UTF-8")
f2 = open("C:/Users/USER/OneDrive/py_learn/pythonProject1/Bill_w.txt","w",encoding="UTF-8")
#print(f1.read())
for line in f1:
    if line.__contains__("测试") :
        continue
    else:
        f2.write(line)

f2.flush()
f1.close()
f2.close()