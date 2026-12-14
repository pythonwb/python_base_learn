import os
# ========== 导入必要的库 ==========

# 导入FastAPI框架的核心组件
# FastAPI: 用于创建API应用
# HTTPException: 用于抛出HTTP异常
# Depends: 用于依赖注入（如获取数据库会话）
# Query: 用于处理查询参数
from fastapi import FastAPI, HTTPException, Depends, Query

# 导入SQLAlchemy的核心查询组件
# select, update, delete: 用于构建查询语句
# and_, or_: 用于组合多个查询条件
# func: 用于调用SQL函数（如count, avg等）
# text: 用于执行原始SQL语句
from sqlalchemy import select, update, delete, and_, or_, func, text

# 导入SQLAlchemy的ORM组件
# selectinload: 用于预加载关联数据（一对多关系）
# joinedload: 用于预加载关联数据（多对一关系）
from sqlalchemy.orm import selectinload, joinedload

# 导入异步数据库会话
from sqlalchemy.ext.asyncio import AsyncSession

# 导入Python类型提示
from typing import Optional, List

# 导入创建异步引擎和会话工厂的组件
# create_async_engine: 创建数据库引擎
# async_sessionmaker: 创建会话工厂
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

# 导入声明式基类，用于定义ORM模型
from sqlalchemy.orm import declarative_base

# 再次导入Depends（已导入，但保留）
from fastapi import Depends

# ========== 数据库配置部分 ==========

# 数据库连接字符串
# 格式：mysql+aiomysql://用户名:密码@主机:端口/数据库名?字符集
# aiomysql是MySQL的异步驱动
ASYNC_DATABASE_URL = os.environ['ASYNC_DATABASE_URL']

# 创建异步数据库引擎
# echo=True: 在控制台打印所有执行的SQL语句，便于调试
# pool_pre_ping=True: 每次从连接池获取连接时，会先检测连接是否有效
# pool_recycle=3600: 连接在3600秒（1小时）后会被回收，避免MySQL连接超时
async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=True,
    pool_pre_ping=True,
    pool_recycle=3600,
)

# 创建异步会话工厂
# bind=async_engine: 绑定到上面创建的引擎
# class_=AsyncSession: 指定会话类型为异步会话
# expire_on_commit=False: 提交后不使对象过期，可以继续访问对象的属性
async_session_factory = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# 创建声明式基类
# 所有ORM模型都将继承自这个基类
Base = declarative_base()

# ========== 数据库会话依赖 ==========

# 定义一个依赖注入函数，用于获取数据库会话
# async def: 定义异步函数
# -> AsyncSession: 返回类型注解，表示返回一个异步会话对象
async def get_db() -> AsyncSession:
    """获取数据库会话的依赖注入函数
    
    使用示例：
    @app.get("/items")
    async def get_items(db: AsyncSession = Depends(get_db)):
        # 在这里使用db进行数据库操作
        pass
    """
    # 使用async with语句管理会话生命周期
    # 确保会话在使用后正确关闭
    async with async_session_factory() as session:
        # yield关键字将session提供给依赖此函数的路由处理函数
        # 当路由处理函数执行完毕后，会继续执行此函数的剩余代码
        yield session






# ========== 数据模型定义部分 ==========

# 导入SQLAlchemy的数据类型
# String: 字符串类型
# Integer: 整数类型
# Float: 浮点数类型
# DateTime: 日期时间类型
# ForeignKey: 外键类型，用于建立表之间的关系
from sqlalchemy import String, Integer, Float, DateTime, ForeignKey, func, text

# 导入SQLAlchemy的ORM映射组件
# Mapped: 类型注解，用于声明模型字段
# mapped_column: 用于定义列的属性
# relationship: 用于定义表之间的关系
from sqlalchemy.orm import Mapped, mapped_column, relationship

# 导入Python的datetime类型
from datetime import datetime


class Author(Base):
    """作者模型
    
    继承自Base，对应数据库中的authors表
    使用现代SQLAlchemy 2.0的映射语法
    """
    # 指定数据库表名
    __tablename__ = "authors"

    # 定义id字段
    # Mapped[int]: 类型注解，表示这是一个整数类型的字段
    # mapped_column: 定义列的属性
    #   primary_key=True: 设置为主键
    #   autoincrement=True: 自动递增
    #   index=True: 为该列创建索引，加快查询速度
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, index=True)
    
    # 定义name字段
    # String(100): 字符串类型，最大长度100
    # nullable=False: 不允许为空
    # index=True: 创建索引，方便按姓名搜索
    name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    
    # 定义bio字段（作者简介）
    # String(500): 字符串类型，最大长度500
    # nullable=True: 允许为空
    bio: Mapped[str] = mapped_column(String(500), nullable=True)
    
    # 定义created_at字段（创建时间）
    # DateTime: 日期时间类型
    # server_default=func.now(): 使用数据库函数now()作为默认值
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # 定义与Book的关系：一对多关系
    # 一个作者可以有多本书
    # back_populates="author": 指向Book模型中的author字段，建立双向关系
    # cascade="all, delete-orphan": 级联操作，删除作者时自动删除其所有书籍
    books: Mapped[list["Book"]] = relationship(back_populates="author", cascade="all, delete-orphan")


class Book(Base):
    """书籍模型
    
    继承自Base，对应数据库中的books表
    """
    # 指定数据库表名
    __tablename__ = "books"

    # 定义id字段
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, index=True)
    
    # 定义title字段（书名）
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    
    # 定义price字段（价格）
    price: Mapped[float] = mapped_column(Float, nullable=False)
    
    # 定义author_id字段（作者ID，外键）
    # ForeignKey("authors.id", ondelete="CASCADE"): 外键关联到authors表的id列
    #   ondelete="CASCADE": 当作者被删除时，级联删除其所有书籍
    # nullable=False: 不允许为空
    # index=True: 创建索引，加快按作者查询书籍的速度
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id", ondelete="CASCADE"), nullable=False, index=True)
    
    # 定义created_at字段（创建时间）
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # 定义与Author的关系：多对一关系
    # 多本书可以属于同一个作者
    # back_populates="books": 指向Author模型中的books字段，建立双向关系
    author: Mapped["Author"] = relationship(back_populates="books")


# ========== Pydantic模型定义部分 ==========

# 导入Pydantic的核心组件
# BaseModel: 所有Pydantic模型的基类
# ConfigDict: 用于配置模型的行为
from pydantic import BaseModel, ConfigDict

# 导入Python的datetime类型
from datetime import datetime

# 导入Python的类型提示
from typing import Optional, List


# ========== 作者相关的Pydantic模型 ==========

class AuthorBase(BaseModel):
    """作者基础模型
    
    包含作者的基本字段，作为其他模型的基类
    """
    name: str  # 作者姓名，必填
    bio: Optional[str] = None  # 作者简介，可选


class AuthorCreate(AuthorBase):
    """创建作者模型
    
    继承自AuthorBase，用于创建作者时的请求体验证
    """
    pass  # 直接继承AuthorBase的所有字段


class AuthorUpdate(BaseModel):
    """更新作者模型
    
    用于更新作者时的请求体验证
    所有字段都是可选的，因为更新时可能只更新部分字段
    """
    name: Optional[str] = None  # 作者姓名，可选
    bio: Optional[str] = None  # 作者简介，可选


class AuthorResponse(AuthorBase):
    """作者响应模型
    
    用于返回作者数据的响应
    包含基础字段和数据库生成的字段
    """
    id: int  # 作者ID，由数据库生成
    created_at: datetime  # 创建时间，由数据库生成
    books: List["BookResponse"] = []  # 嵌套书籍列表，默认为空列表

    # 配置模型可以从ORM对象创建
    # from_attributes=True: 允许从SQLAlchemy模型对象创建Pydantic模型
    model_config = ConfigDict(from_attributes=True)


# ========== 书籍相关的Pydantic模型 ==========

class BookBase(BaseModel):
    """书籍基础模型
    
    包含书籍的基本字段，作为其他模型的基类
    """
    title: str  # 书名，必填
    price: float  # 价格，必填
    author_id: int  # 作者ID，必填


class BookCreate(BookBase):
    """创建书籍模型
    
    继承自BookBase，用于创建书籍时的请求体验证
    """
    pass  # 直接继承BookBase的所有字段


class BookUpdate(BaseModel):
    """更新书籍模型
    
    用于更新书籍时的请求体验证
    所有字段都是可选的，因为更新时可能只更新部分字段
    """
    title: Optional[str] = None  # 书名，可选
    price: Optional[float] = None  # 价格，可选
    author_id: Optional[int] = None  # 作者ID，可选


class BookResponse(BookBase):
    """书籍响应模型
    
    用于返回书籍数据的响应
    包含基础字段和数据库生成的字段
    """
    id: int  # 书籍ID，由数据库生成
    created_at: datetime  # 创建时间，由数据库生成
    author: Optional[AuthorResponse] = None  # 嵌套作者信息，可选

    # 配置模型可以从ORM对象创建
    model_config = ConfigDict(from_attributes=True)


# ========== 解决循环依赖 ==========

# 更新AuthorResponse模型，以解决循环引用问题
# AuthorResponse中引用了BookResponse，BookResponse中又引用了AuthorResponse
# model_rebuild()方法会重新构建模型，解析前向引用
AuthorResponse.model_rebuild()














# ========== FastAPI应用初始化 ==========

# 创建FastAPI应用实例
# title参数用于设置API的标题
app = FastAPI(title="高级图书管理API")


# ========== 应用生命周期管理 ==========

@app.on_event("startup")
async def init_db():
    """应用启动时执行的函数
    
    用于初始化数据库表结构
    """
    # 使用async_engine.begin()创建一个事务连接
    # 确保所有表创建操作在一个事务中完成
    async with async_engine.begin() as conn:
        # run_sync()方法用于同步执行创建表的操作
        # Base.metadata.create_all会根据所有继承自Base的模型创建对应的表
        # 如果表已存在，则不会重复创建
        await conn.run_sync(Base.metadata.create_all)

@app.on_event("shutdown")
async def close_db():
    """应用关闭时执行的函数
    
    用于清理数据库连接资源
    """
    # dispose()方法会关闭所有数据库连接
    # 释放数据库连接池中的所有连接
    await async_engine.dispose()

# ========== 作者相关路由 ==========

@app.post("/authors", response_model=AuthorResponse, status_code=201)
async def create_author(author: AuthorCreate, db: AsyncSession = Depends(get_db)):
    """创建作者
    
    参数:
        author: 作者数据，包含name和bio字段
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        新创建的作者信息，包含数据库生成的id和created_at字段
    """
    # 使用AuthorCreate模型的数据创建Author对象
    # **author.model_dump()将Pydantic模型转换为字典，并解包为关键字参数
    new_author = Author(**author.model_dump())
    
    # 将新创建的作者对象添加到数据库会话中
    db.add(new_author)
    
    # 提交事务，将更改保存到数据库
    await db.commit()
    
    # 刷新对象，获取数据库生成的字段值（如id和created_at）
    await db.refresh(new_author)
    
    # 返回新创建的作者对象
    return new_author

@app.get("/authors", response_model=list[AuthorResponse])
async def list_authors(
    skip: int = 0,
    limit: int = 10,
    name: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """条件查询作者：按名称模糊搜索，分页
    
    参数:
        skip: 跳过的记录数，用于分页，默认为0
        limit: 每页的记录数，用于分页，默认为10
        name: 作者姓名，用于模糊搜索，可选
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        作者列表，符合查询条件的作者对象
    """
    # 创建查询语句，查询所有作者
    stmt = select(Author)
    
    # 如果提供了name参数，则添加模糊查询条件
    # like()方法用于模糊匹配，%表示任意多个字符
    if name:
        stmt = stmt.where(Author.name.like(f"%{name}%"))
    
    # 添加分页条件
    # offset()方法设置跳过的记录数
    # limit()方法设置返回的记录数
    stmt = stmt.offset(skip).limit(limit)
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 返回查询结果
    # scalars()方法获取查询结果中的标量值（即Author对象）
    # all()方法获取所有结果
    return result.scalars().all()

@app.get("/authors/{author_id}", response_model=AuthorResponse)
async def get_author(author_id: int, db: AsyncSession = Depends(get_db)):
    """获取作者详情，同时加载其所有书籍（使用 selectinload 避免 N+1）
    
    参数:
        author_id: 作者ID，路径参数
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        作者详情，包含其所有书籍
    
    异常:
        HTTPException: 如果作者不存在，返回404错误
    """
    # 创建查询语句，查询指定ID的作者
    # selectinload(Author.books)用于预加载作者的所有书籍
    # 这样可以避免N+1查询问题（即查询作者时，为每个作者单独查询其书籍）
    stmt = select(Author).where(Author.id == author_id).options(selectinload(Author.books))
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 获取查询结果
    # scalar_one_or_none()方法获取单个结果，如果没有结果则返回None
    author = result.scalar_one_or_none()
    
    # 如果作者不存在，抛出404异常
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    
    # 返回作者对象
    return author

@app.patch("/authors/{author_id}", response_model=AuthorResponse)
async def update_author(author_id: int, author_update: AuthorUpdate, db: AsyncSession = Depends(get_db)):
    """更新作者信息
    
    参数:
        author_id: 作者ID，路径参数
        author_update: 更新的作者数据，只包含需要更新的字段
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        更新后的作者信息
    
    异常:
        HTTPException: 如果作者不存在，返回404错误
    """
    # 创建查询语句，查询指定ID的作者
    stmt = select(Author).where(Author.id == author_id)
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 获取查询结果
    author = result.scalar_one_or_none()
    
    # 如果作者不存在，抛出404异常
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")

    # 将Pydantic模型转换为字典，只包含设置了值的字段
    # exclude_unset=True表示只包含请求中明确提供的字段
    update_data = author_update.model_dump(exclude_unset=True)
    
    # 遍历更新数据，逐个更新作者对象的属性
    for field, value in update_data.items():
        setattr(author, field, value)

    # 提交事务，将更改保存到数据库
    await db.commit()
    
    # 刷新对象，获取更新后的数据
    await db.refresh(author)
    
    # 返回更新后的作者对象
    return author

@app.delete("/authors/{author_id}", status_code=204)
async def delete_author(author_id: int, db: AsyncSession = Depends(get_db)):
    """删除作者，其所有书籍也会级联删除（模型设置了 ondelete="CASCADE"）
    
    参数:
        author_id: 作者ID，路径参数
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        None，HTTP状态码为204（No Content）
    
    异常:
        HTTPException: 如果作者不存在，返回404错误
    """
    # 创建查询语句，查询指定ID的作者
    stmt = select(Author).where(Author.id == author_id)
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 获取查询结果
    author = result.scalar_one_or_none()
    
    # 如果作者不存在，抛出404异常
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")

    # 删除作者对象
    # 由于模型中设置了cascade="all, delete-orphan"和ondelete="CASCADE"
    # 删除作者时，其所有书籍也会被自动删除
    await db.delete(author)
    
    # 提交事务，将更改保存到数据库
    await db.commit()
    
    # 返回None，HTTP状态码为204（No Content）
    return None

# ========== 书籍相关路由 ==========
@app.post("/books", response_model=BookResponse, status_code=201)
async def create_book(book: BookCreate, db: AsyncSession = Depends(get_db)):
    """创建书籍，自动关联作者
    
    参数:
        book: 书籍数据，包含title、price和author_id字段
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        新创建的书籍信息，包含数据库生成的id和created_at字段
    
    异常:
        HTTPException: 如果作者不存在，返回404错误
    """
    # 检查作者是否存在
    author_stmt = select(Author).where(Author.id == book.author_id)
    author_result = await db.execute(author_stmt)
    if not author_result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Author not found")

    # 使用BookCreate模型的数据创建Book对象
    # **book.model_dump()将Pydantic模型转换为字典，并解包为关键字参数
    new_book = Book(**book.model_dump())
    
    # 将新创建的书籍对象添加到数据库会话中
    db.add(new_book)
    
    # 提交事务，将更改保存到数据库
    await db.commit()
    
    # 刷新对象，获取数据库生成的字段值（如id和created_at）
    await db.refresh(new_book)
    
    # 返回新创建的书籍对象
    return new_book

@app.get("/books/{book_id}", response_model=BookResponse)
async def get_book(book_id: int, db: AsyncSession = Depends(get_db)):
    """获取书籍详情，同时加载作者信息
    
    参数:
        book_id: 书籍ID，路径参数
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        书籍详情，包含作者信息
    
    异常:
        HTTPException: 如果书籍不存在，返回404错误
    """
    # 创建查询语句，查询指定ID的书籍
    # joinedload(Book.author)用于预加载书籍的作者信息
    # 这样可以避免N+1查询问题（即查询书籍时，为每本书单独查询其作者）
    stmt = select(Book).where(Book.id == book_id).options(joinedload(Book.author))
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 获取查询结果
    # unique()方法确保结果中没有重复的书籍对象
    # scalar_one_or_none()方法获取单个结果，如果没有结果则返回None
    book = result.unique().scalar_one_or_none()
    
    # 如果书籍不存在，抛出404异常
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # 返回书籍对象
    return book

@app.get("/books", response_model=list[BookResponse])
async def list_books(
    skip: int = 0,
    limit: int = 10,
    title: Optional[str] = None,
    author_name: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    复杂条件查询书籍：
    - 模糊搜索书名
    - 按作者姓名搜索
    - 价格范围筛选
    
    参数:
        skip: 跳过的记录数，用于分页，默认为0
        limit: 每页的记录数，用于分页，默认为10
        title: 书名，用于模糊搜索，可选
        author_name: 作者姓名，用于模糊搜索，可选
        min_price: 最低价格，用于价格范围筛选，可选
        max_price: 最高价格，用于价格范围筛选，可选
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        书籍列表，符合查询条件的书籍对象
    """
    # 创建查询语句，查询所有书籍
    # joinedload(Book.author)用于预加载书籍的作者信息
    # 这样可以避免N+1查询问题（即查询书籍时，为每本书单独查询其作者）
    stmt = select(Book).options(joinedload(Book.author))

    # 如果提供了title参数，则添加模糊查询条件
    if title:
        stmt = stmt.where(Book.title.like(f"%{title}%"))
    
    # 如果提供了author_name参数，则添加模糊查询条件
    # 需要关联作者表进行条件筛选
    if author_name:
        stmt = stmt.join(Book.author).where(Author.name.like(f"%{author_name}%"))
    
    # 如果提供了min_price参数，则添加价格范围查询条件
    if min_price is not None:
        stmt = stmt.where(Book.price >= min_price)
    
    # 如果提供了max_price参数，则添加价格范围查询条件
    if max_price is not None:
        stmt = stmt.where(Book.price <= max_price)

    # 添加分页条件
    stmt = stmt.offset(skip).limit(limit)
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 获取查询结果
    # unique()方法确保结果中没有重复的书籍对象
    # scalars()方法获取查询结果中的标量值（即Book对象）
    # all()方法获取所有结果
    books = result.unique().scalars().all()
    
    # 返回书籍列表
    return books

@app.patch("/books/{book_id}", response_model=BookResponse)
async def update_book(book_id: int, book_update: BookUpdate, db: AsyncSession = Depends(get_db)):
    """更新书籍
    
    参数:
        book_id: 书籍ID，路径参数
        book_update: 更新的书籍数据，只包含需要更新的字段
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        更新后的书籍信息
    
    异常:
        HTTPException: 如果书籍不存在，返回404错误
    """
    # 创建查询语句，查询指定ID的书籍
    stmt = select(Book).where(Book.id == book_id)
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 获取查询结果
    book = result.scalar_one_or_none()
    
    # 如果书籍不存在，抛出404异常
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    # 将Pydantic模型转换为字典，只包含设置了值的字段
    # exclude_unset=True表示只包含请求中明确提供的字段
    update_data = book_update.model_dump(exclude_unset=True)
    
    # 遍历更新数据，逐个更新书籍对象的属性
    for field, value in update_data.items():
        setattr(book, field, value)

    # 提交事务，将更改保存到数据库
    await db.commit()
    
    # 刷新对象，获取更新后的数据
    await db.refresh(book)
    
    # 返回更新后的书籍对象
    return book

@app.delete("/books/{book_id}", status_code=204)
async def delete_book(book_id: int, db: AsyncSession = Depends(get_db)):
    """删除书籍
    
    参数:
        book_id: 书籍ID，路径参数
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        None，HTTP状态码为204（No Content）
    
    异常:
        HTTPException: 如果书籍不存在，返回404错误
    """
    # 创建查询语句，查询指定ID的书籍
    stmt = select(Book).where(Book.id == book_id)
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 获取查询结果
    book = result.scalar_one_or_none()
    
    # 如果书籍不存在，抛出404异常
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    # 删除书籍对象
    await db.delete(book)
    
    # 提交事务，将更改保存到数据库
    await db.commit()
    
    # 返回None，HTTP状态码为204（No Content）
    return None

# ========== 高级查询示例 ==========

@app.get("/authors/stats")
async def author_statistics(db: AsyncSession = Depends(get_db)):
    """
    聚合统计：每个作者的书籍数量、平均价格、最高价格
    使用 group_by 和聚合函数
    
    参数:
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        统计结果列表，每个元素包含作者姓名、书籍数量、平均价格和最高价格
    """
    # 创建聚合查询语句
    # select()方法用于选择要查询的列
    # func.count()用于计算数量
    # func.avg()用于计算平均值
    # func.max()用于获取最大值
    # label()方法用于给计算结果起别名
    stmt = select(
        Author.name,
        func.count(Book.id).label("book_count"),
        func.avg(Book.price).label("avg_price"),
        func.max(Book.price).label("max_price")
    # join()方法用于连接多个表
    # group_by()方法用于分组，按作者ID分组
    ).join(Book, Author.id == Book.author_id).group_by(Author.id)
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 返回查询结果
    # mappings()方法将结果转换为字典列表
    # all()方法获取所有结果
    return result.mappings().all()

@app.get("/books/price-rank")
async def price_rank(db: AsyncSession = Depends(get_db)):
    """
    窗口函数示例：对每个作者的所有书籍按价格排名
    使用 row_number() over (partition by author_id order by price desc)
    
    参数:
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        排名结果列表，每个元素包含书籍信息和排名
    """
    # 使用 text() 构建原始 SQL 窗口函数，确保数据库支持
    # ROW_NUMBER() OVER (PARTITION BY b.author_id ORDER BY b.price DESC) 是窗口函数
    # PARTITION BY b.author_id 表示按作者分组
    # ORDER BY b.price DESC 表示按价格降序排序
    # AS price_rank 表示给排名结果起别名为price_rank
    stmt = text("""
        SELECT
            b.id,
            b.title,
            b.price,
            a.name as author_name,
            ROW_NUMBER() OVER (PARTITION BY b.author_id ORDER BY b.price DESC) AS price_rank
        FROM books b
        JOIN authors a ON b.author_id = a.id
        ORDER BY a.id, price_rank
    """)
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 返回字典列表
    # row._mapping 将每一行结果转换为字典
    # dict() 将字典对象转换为Python字典
    # for row in result.fetchall() 遍历所有结果
    return [dict(row._mapping) for row in result.fetchall()]

@app.get("/books/search")
async def full_text_search(
    q: str = Query(..., min_length=1, description="搜索关键词"),
    db: AsyncSession = Depends(get_db)
):
    """
    模糊搜索：在书名和作者姓名中同时搜索
    演示 OR 条件
    
    参数:
        q: 搜索关键词，必填，最小长度为1
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        书籍列表，包含书名或作者姓名匹配关键词的书籍
    """
    # 创建查询语句，查询所有书籍
    # joinedload(Book.author)用于预加载书籍的作者信息
    # where()方法用于添加查询条件
    # or_()方法用于组合多个OR条件
    # Book.title.like(f"%{q}%")表示书名包含关键词
    # Book.author.has(Author.name.like(f"%{q}%"))表示作者姓名包含关键词
    stmt = select(Book).options(joinedload(Book.author)).where(
        or_(
            Book.title.like(f"%{q}%"),
            Book.author.has(Author.name.like(f"%{q}%"))  # 使用 has 进行关联表条件
        )
    )
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 获取查询结果
    # unique()方法确保结果中没有重复的书籍对象
    # scalars()方法获取查询结果中的标量值（即Book对象）
    # all()方法获取所有结果
    books = result.unique().scalars().all()
    
    # 返回书籍列表
    return books

@app.get("/books/by-author/{author_id}")
async def books_by_author(author_id: int, db: AsyncSession = Depends(get_db)):
    """获取某个作者的所有书籍，按价格排序
    
    参数:
        author_id: 作者ID，路径参数
        db: 数据库会话，通过依赖注入自动获取
    
    返回:
        书籍列表，指定作者的所有书籍，按价格降序排列
    """
    # 创建查询语句，查询指定作者的所有书籍
    # where()方法用于添加查询条件
    # order_by()方法用于排序，Book.price.desc()表示按价格降序排列
    stmt = select(Book).where(Book.author_id == author_id).order_by(Book.price.desc())
    
    # 执行查询
    result = await db.execute(stmt)
    
    # 返回查询结果
    # scalars()方法获取查询结果中的标量值（即Book对象）
    # all()方法获取所有结果
    return result.scalars().all()