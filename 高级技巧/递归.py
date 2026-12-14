# 递归在编程中是一种非常重要的算法
# 递归： 即方法（函数）自己调用自己的一种特殊编程写法
# 如：def func():
#        if ....:
#            func()
#      return


# 函数调用自己，即称之为递归调用。

import os


# def test_os():
#     print(os.listdir())  # 获取文件夹下的列表(列出路径下的内容)
#     print(os.path.isdir())  # 获取判断指定的路径是不是文件夹
#     print(os.path.exists())  # 判断路径是否存在

def get_file_recursion_from_dir(path):
    """
    从指定文件夹中使用递归的方式获取所有的文件列表
    :param path:被判断的文件夹
    :return: list,包含全部文件的列表
    """
    print(f"当前判断的文件夹是：{path}")
    # 定义一个空的文件列表
    file_list = []
    # 判断路径是否存在,如果存在则获取当前路径下的内容
    if os.path.exists(path):
        for f in os.listdir(path):
            # 通过新的内容创建新的地址
            new_path = path + "/" + f
            # 判断文件类型是文件还是文件夹
            if os.path.isdir(new_path):
                # 进入到这里表面这个内容是文件夹不是文件,那么就该重复前面的内容进行递归
                file_list += get_file_recursion_from_dir(new_path)  # 因为函数最终返回结果为list 所以此处应该将递归得到的文件列表进行合并
            else:
                # 是文件就新增到文件列表中
                file_list.append(new_path)
    else:
        print(f"指定的目录{path}不存在")
        return []

    return file_list


if __name__ == '__main__':
    file_lists = get_file_recursion_from_dir(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\高级技巧\test\投放跟踪')
    print(file_lists)
    import pandas as pd
    for i in file_lists:
        print(i)
        df= pd.read_excel(i,sheet_name='主数据')
        print(df)
        pass
