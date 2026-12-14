"""
异常处理模块
提供统一的异常处理机制，包括HTTP异常、数据库异常和通用异常的处理
"""

import traceback
from typing import Any, Optional

from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from starlette import status


# 开发模式配置
DEBUG_MODE = True  # 生产环境应设置为False


async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    """
    处理 HTTPException 异常

    参数:
        request (Request): FastAPI中的请求对象
        exc (HTTPException): HTTP异常对象

    返回:
        JSONResponse: 返回一个JSON响应，包含错误信息和HTTP状态码
    """
    # HTTPException 通常是业务逻辑主动抛出的，data保持None
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "code": exc.status_code,
            "message": exc.detail,
            "data": None
        }
    )


async def integrity_error_handler(request: Request, exc: IntegrityError) -> JSONResponse:
    """
    处理数据库完整性约束错误

    参数:
        request (Request): FastAPI中的请求对象
        exc (IntegrityError): 数据库完整性错误对象

    返回:
        JSONResponse: 返回一个JSON响应，包含错误信息和HTTP状态码
    """
    error_msg = str(exc.orig) if hasattr(exc, 'orig') else str(exc)

    # 判断具体的约束错误类型
    if "username_UNIQUE" in error_msg or "Duplicate entry" in error_msg:
        detail = "用户名已存在"
    elif "email_UNIQUE" in error_msg:
        detail = "邮箱已被注册"
    elif "FOREIGN KEY" in error_msg:
        detail = "关联数据不存在"
    else:
        detail = "数据约束冲突，请检查输入"

    # 开发模式下返回详细错误信息
    error_data = None
    if DEBUG_MODE:
        error_data = {
            "error_type": type(exc).__name__,
            "error_detail": error_msg,
            "traceback": traceback.format_exc(),
            "path": str(request.url)
        }

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "code": 500,
            "message": detail,
            "data": error_data
        }
    )


async def sqlalchemy_error_handler(request: Request, exc: SQLAlchemyError) -> JSONResponse:
    """
    处理 SQLAlchemy 数据库错误

    参数:
        request (Request): FastAPI中的请求对象
        exc (SQLAlchemyError): SQLAlchemy抛出的异常对象

    返回:
        JSONResponse: 返回一个JSON响应，包含错误信息和HTTP状态码
    """
    # 开发模式下返回详细错误信息
    error_data = None
    if DEBUG_MODE:
        error_data = {
            "error_type": type(exc).__name__,
            "error_detail": str(exc),
            # 格式化异常信息为字符串，方便日志记录和调试
            "traceback": traceback.format_exc(),
            "path": str(request.url)
        }

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "code": 500,
            "message": "数据库操作失败，请稍后重试",
            "data": error_data
        }
    )


async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    处理所有未捕获的异常

    参数:
        request (Request): FastAPI中的请求对象
        exc (Exception): 未捕获的异常对象

    返回:
        JSONResponse: 返回一个JSON响应，包含错误信息和HTTP状态码
    """
    # 开发模式下返回详细错误信息
    error_data = None
    if DEBUG_MODE:
        error_data = {
            "error_type": type(exc).__name__,
            "error_detail": str(exc),
            # 格式化异常信息为字符串，方便日志记录和调试
            "traceback": traceback.format_exc(),
            "path": str(request.url)
        }

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "code": 500,
            "message": "服务器内部错误",
            "data": error_data
        }
    )
