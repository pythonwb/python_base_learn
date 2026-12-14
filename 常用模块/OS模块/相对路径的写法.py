# 相对路径是相对于当前工作目录或当前脚本文件所在目录的路径。
# 在Python中，有几种常见的相对路径写法，包括使用"./"表示当前目录、使用"../"表示上级目录、使用os模块的方法等。
#
# 1. 使用"./"表示当前目录：


# 假设当前工作目录是"/home/USER"
file_path = "./data/file.txt"
# 表示在当前工作目录下的data文件夹中的file.txt文件


# 2. 使用"../"表示上级目录：


# 假设当前工作目录是"/home/USER"
file_path = "../data/file.txt"
# 表示在当前工作目录的上级目录中的data文件夹中的file.txt文件


# 3. 使用os模块的方法：

import os

# 获取当前脚本文件所在目录
script_dir = os.path.dirname(__file__)
# 构建相对路径
file_path = os.path.join(script_dir, "data", "file.txt")


