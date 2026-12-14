# 文件合并
import glob
# 取出目录下所有XLSX格式的文件
file_path =r'Z:\部门共享\数据会员中心\ERP库存数据\单品销售汇总'
#在`glob`模块中，通配符`*`不需要正则表达式的点号`.`
# 通配符`*`在`glob`中用于匹配任何字符序列，而不需要正则表达式的点号`.`来表示任意字符。
# files = glob.glob(file_path + '\\。*.xlsx') 错误示例
files = glob.glob(file_path + '\\*.xlsx')
print(files)
# 列表推导出对象
# dflist = [pd.read_excel(i, usecols=cols) for i in files]
# df = pd.concat(dflist) # 合并