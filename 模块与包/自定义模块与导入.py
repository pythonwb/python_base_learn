import my_mode

my_mode.my_add(2, 5)

# 或者使用 from
from my_mode import my_add

my_add(9, 9)

# 导入不同模块的同名功能
from my_mode import my_add
from my_mode2 import my_add

# 此时 后面导入的模块功能会覆盖前面导入的模块功能
my_add(5,8)

# __main__变量
from my_mode3 import my_add
my_add(1,6)

#  如果一个模块文件中有"_all_变量,当使用from xxx import *语法时,只能导入__all__变量这个列表中的元素
from my_mode4 import *  #此时只会导入__all__变量列表中的元素,也就是'testa'
test_a(3,4)
# test_b(5,6) # 此处无法运行