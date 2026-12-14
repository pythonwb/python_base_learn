import os
# -*- coding: utf-8 -*-
"""
FastAPI + SQLAlchemy 2.0 异步 ORM 示例

本文件演示了如何使用 SQLAlchemy 2.0 的异步特性与 FastAPI 结合进行数据库操作。
主要包括：
1. 异步数据库引擎配置
2. ORM 模型定义
3. FastAPI 生命周期管理（启动时建表，关闭时释放连接）
4. 基本的 CRUD 操作示例
"""

# 导入必要的模块
from datetime import datetime
from typing import AsyncGenerator

from fastapi.params import Depends
# 导入 SQLAlchemy 相关组件
from sqlalchemy import DateTime, func, String, Float
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
# 导入 select 函数用于构建查询
from sqlalchemy import select

# 导入 FastAPI 相关组件
from fastapi import FastAPI
from contextlib import asynccontextmanager


# ==================== 数据库配置 ====================

# 数据库连接 URL
# 格式说明：mysql+aiomysql://用户名:密码@主机:端口/数据库名?字符集参数
# 注意：在生产环境中，建议将数据库连接信息存储在环境变量中，而不是硬编码在代码中
ASYNC_DATABASE_URL = os.environ['ASYNC_DATABASE_URL']

# 创建异步数据库引擎
# create_async_engine: 创建支持异步操作的数据库引擎
# 参数说明：
#   - ASYNC_DATABASE_URL: 数据库连接字符串
#   - echo=True: 在控制台输出执行的 SQL 语句，便于调试；生产环境建议设为 False
async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=True
)

# 创建异步会话工厂
# async_sessionmaker: 创建会话工厂，用于生成数据库会话（Session）
# 参数说明：
#   - bind=async_engine: 绑定到上面创建的异步引擎
#   - class_=AsyncSession: 指定会话类型为异步会话
#   - expire_on_commit=False: 提交后不过期对象，允许在事务外访问对象属性
async_session_factory = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)


# ==================== 模型定义 ====================

# 定义基类
# DeclarativeBase: SQLAlchemy 2.0 新增的声明式基类，用于定义 ORM 模型
# 所有 ORM 模型都应继承自这个基类
class Base(DeclarativeBase):
    """
    所有 ORM 模型的基类，包含通用的字段和方法
    """
    # 创建时间字段
    # server_default=func.now(): 使用数据库服务器的当前时间作为默认值
    create_time: Mapped[datetime] = mapped_column(
        DateTime, 
        server_default=func.now(), 
        comment="创建时间"
    )
    
    # 更新时间字段
    # server_default=func.now(): 插入时使用数据库服务器的当前时间
    # onupdate=func.now(): 更新记录时自动更新为当前时间
    update_time: Mapped[datetime] = mapped_column(
        DateTime, 
        server_default=func.now(), 
        onupdate=func.now(),
        comment="更新时间"
    )


class Book(Base):
    """
    书籍模型类，对应数据库中的 book 表
    继承自 Base 类，自动包含 create_time 和 update_time 字段
    """
    # 指定对应的数据库表名
    __tablename__ = "book"

    # 主键 ID
    # primary_key=True: 指定该字段为主键
    id: Mapped[int] = mapped_column(primary_key=True, comment='书籍编号')
    
    # 书名字段
    # String(255): 指定字段类型为 VARCHAR，最大长度为 255
    book_name: Mapped[str] = mapped_column(String(255), comment="书名")
    
    # 作者字段
    auther: Mapped[str] = mapped_column(String(255), comment="作者")
    
    # 价格字段
    # Float(precision=16): 指定字段类型为浮点数，精度为 16 位
    price: Mapped[float] = mapped_column(Float(precision=16), comment="价格")
    
    # 出版社字段
    publish: Mapped[str] = mapped_column(String(255), comment="出版社")


# ==================== 生命周期管理 ====================

# 定义生命周期管理函数
# @asynccontextmanager: 装饰器，将普通函数转换为异步上下文管理器
# 该函数将在 FastAPI 应用启动和关闭时执行相应的操作
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    """
    FastAPI 应用生命周期管理函数
    
    启动时执行：
    - 检查并创建数据库表（如果不存在）
    
    关闭时执行：
    - 释放数据库连接
    """
    # 启动时执行：建表
    # async_engine.begin(): 创建一个异步数据库连接上下文
    # conn.run_sync(): 在异步连接中运行同步函数
    # Base.metadata.create_all: 创建所有继承自 Base 的模型对应的数据库表
    # 注意：在生产环境中，通常使用 Alembic 进行数据库迁移，而不是直接代码建表
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("数据库表创建/检查完成")

    # yield 关键字将控制权交还给 FastAPI 应用
    # 应用运行期间，代码将在此处挂起，直到应用关闭
    yield

    # 关闭时执行：释放引擎连接
    # dispose(): 关闭所有数据库连接，释放资源
    await async_engine.dispose()
    print("数据库连接已关闭")


# 创建 FastAPI 应用实例，并传入生命周期管理函数
# lifespan 参数指定应用的生命周期管理函数
app = FastAPI(lifespan=lifespan)


# ==================== 路由定义 ====================

# 定义根路由
# @app.get(): 装饰器，将函数注册为 GET 请求的处理函数
@app.get("/")
async def root():
    """
    根路由处理函数
    
    返回:
        dict: 包含欢迎消息的字典
    """
    return {'message': "hello world"}


# 需求 :查询功能的接口 ,查询图书-> 依赖注入:创建依赖项获取数据库会话 +Depends 注入路由处理函数
# 创建一个依赖项

async  def get_databases():
    async with async_session_factory() as session: #通过会话工厂创建会话对象
        # 执行操作
        try:
            yield session  # 返回数据库会话对象给路由函数
            # 查询
            await session.commit()  # 提交会话

        except Exception:
            await  session.rollback() # 遇到错误就回滚
            raise
        finally:
            await session.close() # 关闭会话


# 创建路由函数

@app.get("/book/books")
async def query_books(db: AsyncSession = Depends(get_databases)):
    statement = select(Book)  # 构建查询语句

    # 执行查询语句
    result = await db.execute(statement)
    book = result.scalars().all()

    return {"result":book}





# 查询价格>=指定数值的书籍
@app.get("/book/price_query")
async def books_price_query(price,db:AsyncSession=Depends(get_databases)):
    statement = select(Book).where(Book.price>=price)
    result = await db.execute(statement)
    books= result.scalars().all()
    return books

# 模糊查询
# 查询包含"童话"二字的书籍
@app.get("/book_name_like")
async def query_book_like(keyword:str,db:AsyncSession=Depends(get_databases)):
    result  = await db.execute(select(Book).where(Book.book_name.like(f"%{keyword}%")))
    books = result.scalars().all()

    return books


# 聚合查询

@app.get("/books_count")
async def books_avg(db:AsyncSession=Depends(get_databases)):
    # 查询总共有多少本书
    result =await db.execute(select(func.sum(Book.price)))
    #result =await db.execute(select(func.avg(Book.price)))
    #result =await db.execute(select(func.max(Book.price)))
    #result =await db.execute(select(func.min(Book.price)))
    #result =await db.execute(select(func.min(Book.price)))
    avg_price = result.scalar_one_or_none()
    return {avg_price}


# 分页查询

@app.get("/skip_limit")
async def query_skip_limit(skip:int,limit:int,db:AsyncSession=Depends(get_databases)):
    result = await db.execute(select(Book).offset(skip).limit(limit))  # offset:跳过的记录数,limit :返回的记录数
    book_page= result.scalars().all()

    return book_page







# 定义获取所有书籍的路由
@app.get("/books")
async def get_books():
    """
    获取所有书籍的接口
    
    使用 SQLAlchemy 2.0 的查询风格获取数据库中的所有书籍记录
    
    返回:
        dict: 包含所有书籍信息的字典
    """
    # 使用异步会话工厂创建一个数据库会话
    async with async_session_factory() as session:

        
        # 构建查询语句
        # select(Book): 相当于 SQL 中的 "SELECT * FROM book"
        statement = select(Book)
        
        # 执行查询
        # session.execute(): 异步执行 SQL 语句
        result = await session.execute(statement)
        
        # 获取所有结果
        # scalars(): 从结果中提取模型对象
        # all(): 获取所有结果
        books = result.scalars().all()
        
        # 返回查询结果
        return {"books": books}
