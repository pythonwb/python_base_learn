"""
使用
try:
except:

"""
# 异常的演示
# open('D:异常.txt',"r",encoding="UTF-8") #读取一个不存在的文件,会报错


# 基本捕获语法
try:
    open('D:异常.txt', "r", encoding="UTF-8")  # 读取一个不存在的文件,会报错
except:
    # 运行报错执行的代码
    print("出现异常了，因为文件不存在，我将open的模式，改为w模式去打开")
    open('D:异常.txt', "w", encoding="UTF-8")

# 捕获指定的异常
try:
    print(name)  # name 未被定义
except NameError as e:
    print(f"错误类型是:{e}")

# 捕获多个异常
try:
    print(name)  # name 未被定义
    1 / 0
except (NameError, ZeroDivisionError) as e:
    print("出现了变量未定义 或者 除以0的异常错误")

# 捕获全部的异常
try:
    open("D:/automate.txt", "r", encoding="UTF-8")  # 打开一个不存在的文件
except Exception as e:
    print(e)

"""
try:
except:
else:
finally:
语法格式
"""
try:
    open("D:/automate.txt", "r", encoding="UTF-8")  # 打开一个不存在的文件
except Exception as e:
    print(e)
    open("D:/automate.txt", "w", encoding="UTF-8")
else:
    print("没有报错程序正常运行")  # 未报错时执行的语句
finally:
    print("不管程序是否报错,最终我一定执行的语句")
