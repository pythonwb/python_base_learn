def print_file_info(file_name):
    f = None  # None 的本身表示 False 用于最后进行判断
    try:
        f = open(file_name, "r", encoding="UTF-8")
        print(f"文件内容是:\n {f.read()}")
    except Exception as e:
        print(f"文件不存在,{e}")
        #print(type(e))
    finally:
        if f:
            # 为None就不会执行关闭
            f.close()


if __name__ == '__main__':
    print_file_info("D:sdsf")


def append_to_file(file_name, data):
    f = open(file_name,'a', encoding="UTF-8")
    f.write('\n')
    f.write(data)
    f.close()
