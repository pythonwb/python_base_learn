import logging

#日志级别配置
# logging.basicConfig(
#                     filename='my_log.txt', # 设置日志文件名'
#                     encoding='utf-8', # 设置编码格式
#                     #filemode='w' # 设置文件打开模式
#                     level=logging.DEBUG, # 设置日志级别为DEBUG,那么就会从该层级显示和记录
#
#                     )
#
#
#
# # 五种日志类型
#
# # logging.debug('debug')
# # logging.info('info')
# # logging.warning('warning') # note  默认层级
# # logging.error('error')
# # logging.critical('critical')
# x:int=10+10
# logging.info(x)

# 导入其他模块
import other_model

logging.basicConfig(format='%(asctime)s--%(levelname)s-%(module)s-LIN_Number:%(lineno)d',level=logging.INFO)

other_model.func()


