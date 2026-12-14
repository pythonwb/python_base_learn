# module_a.py
import logging
from module_b import do_something


# 注意：setup_logging应该在模块导入时就调用
def setup_logging():
    """在A模块统一配置日志系统"""
    # 先清空现有的处理器
    root_logger = logging.getLogger()
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    # 创建格式化器
    formatter = logging.Formatter(
        '[%(asctime)s] %(name)-12s %(levelname)-8s %(message)s',
        datefmt='%H:%M:%S'
    )

    # 创建并配置处理器
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.DEBUG)

    file_handler = logging.FileHandler('combined.log')
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.DEBUG)

    # 配置根记录器
    root_logger.setLevel(logging.DEBUG)
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)

    # 单独配置module_a记录器的级别
    module_a_logger = logging.getLogger('module_a')
    module_a_logger.setLevel(logging.DEBUG)

    print(f"日志系统已配置。根记录器级别: {root_logger.level}")
    print(f"根记录器处理器数量: {len(root_logger.handlers)}")


def run_a():
    # 确保日志已配置
    root_logger = logging.getLogger()
    if not root_logger.handlers:
        setup_logging()

    logger_a = logging.getLogger('module_a')
    logger_a.info("模块A开始执行")

    # 调用B模块函数
    do_something()

    logger_a.info("模块A结束执行")


# 测试代码
if __name__ == '__main__':
    run_a()