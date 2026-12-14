from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
import logging

from utils.excepetion import http_exception_handler, integrity_error_handler, sqlalchemy_error_handler, \
    general_exception_handler




def register_exception_handlers(app: FastAPI):
    """
    注册全局异常处理器
    异常处理顺序：子类在前，父类在后；具体在前，抽象在后
    """
    # 业务异常
    app.add_exception_handler(HTTPException, http_exception_handler)

    # 数据完整性约束异常
    app.add_exception_handler(IntegrityError, integrity_error_handler)

    # 数据库通用异常
    app.add_exception_handler(SQLAlchemyError, sqlalchemy_error_handler)

    # 兜底异常处理
    app.add_exception_handler(Exception, general_exception_handler)
