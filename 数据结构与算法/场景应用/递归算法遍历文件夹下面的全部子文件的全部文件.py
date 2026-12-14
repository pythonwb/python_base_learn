import os

# 主文件夹路径
main_file_path = r"C:\Users\USER\WPSDrive\1454210514_1\WPS企业云盘\厦门市九四三化妆品有限公司\团队文档\943投放内容"

# 获取主目录下面的文件以及文件夹
os.chdir(main_file_path)
# 递归获取全部子文件路径，并以列表的形式保存
file_path_lst = []


def get_all_file_paths(main_file_path):
    """
    :param main_file_path: 主目录
    :return: 有效文件的列表
    """
    for file in os.listdir(main_file_path):
        try:
            # 新的地址
            new_file_path = os.path.join(main_file_path, file)

            # 判断是否是有效的路径（是否是文件夹）
            if os.path.isdir(new_file_path):
                print("路径有效", new_file_path)
                # 如果是文件夹继续递归
                get_all_file_paths(new_file_path)
                # 判断是否是有效的文件
            elif os.path.isfile(new_file_path):
                file_path_lst.append(new_file_path)
        except Exception as e:
            continue
            print(e)

    return file_path_lst


if __name__ == '__main__':
    all_file = get_all_file_paths(r"Z:\\")
    print(all_file)
    print(len(all_file))

