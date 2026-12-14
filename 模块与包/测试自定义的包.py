from my_utils import file_util
from my_utils import str_util
from my_mode3 import my_add

file_util.print_file_info("/文件/将进酒.txt")

file_util.append_to_file("/文件/将进酒.txt", data="诗仙李白")

s = str_util.str_reverse("qwert")
print(s)
print(str_util.substr('人生苦短,我学Python', 1, 6, 2))
my_add(7,8)
