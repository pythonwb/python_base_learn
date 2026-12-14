# module_b.py
import logging

# 注意：这里使用子记录器
logger_b = logging.getLogger('module_a.module_b')

def do_something():
    # 这些日志会自动传递给父记录器处理
    logger_b.debug("模块B详细调试信息")
    logger_b.info("模块B执行操作")
    logger_b.warning("模块B发出警告")