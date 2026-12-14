import os

from fastapi import FastAPI,Path,Query

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


# 访问/hello ,响应结果:Hello FastApi
@app.get("/hello")
async def get_hello_world():
    return "Hello FastApi"

# 练习:需求:访问路径/10086/user, 响应结果是{"msg":"你好欢迎光临10086客户中心"}

@app.get("/10086/user")
async def user_cent():
    return {"msg":"你好欢迎光临10086客户中心"}
#
# 路径参数
@app.get("/{use_id}/book/{id}/")
async def get_book(use_id:int,id:int):
    return {"id":id,",msg":f"用户{use_id}正在查询这第{id}本书"}

# 路径参数:限制参数类型和范围
from  fastapi import Path

# 使用FastAPI的装饰器定义一个GET路由，路径为"/book/{id}/"
@app.get("/book/{id}/")  # 使用FastAPI的装饰器定义GET路由，路径为"/book/{id}/"
# 定义一个异步函数query_book，接受一个id参数
# 使用Path()对id参数进行验证，限制其值必须在1到99之间

async def query_book(id:int=Path(ge=1,le=99,description="传入的ID值在0-99之间")): # 将id的范围限制在1-99, less than :<=, gather then :>=
    # 返回一个字典，包含id和查询信息
    return {"id":id,",msg":f"用户正在查询这第{id}本书"}

# 练习
"""
需求:定义1个接口，携带路径参数，并使用Path来实现类型注解
具体如下:
1:以新闻分类id为参数设计URL，id范围为1~100
2:以新闻分类名称为参数设计URL，分类名称长度为2~10
"""


#
@app.get("/news/{id}/{capt}")
def read_news(id:int =Path(le=100,ge=1),capt:str =Path(min_length=2,max_length=10)):
    return  {"msg":f"正在阅读的新闻id:{id},分类为{capt}"}


# 需求查询新闻>分页，skip:跳过的记录数， limit:返回的记录数 10
@app.get("/news/new_list")
async def news_limit(skip:int=Query(0,description="跳过的记录数,00-100",le=100,ge=0),limit:int=Query(100,description="返回的记录数 10,限制最多1000条",le=1000)):
    return {"skip":skip,"limit":limit}


"""
需求:设计接口查询图书，要求携带两个查询参数:图书分类和价格
参数具体要求:
>图书分类:默认值为Python开发，长度限制5~255
>价格:限制大小范围50~100
"""
@app.get("/query_book")
async  def query_book_t(book_type:str =Query("Python开发",min_length=4,max_length=255),book_price:float=Query(ge=50,le=100)):
    return {"图书分类":book_type,"价格":book_price}



@app.get("/query_boo333k")
async  def query333_book_t(book_type:str =Query("Python开发",min_length=4,max_length=255),book_price:float=Query(ge=50,le=100)):
    return {"图书分类":book_type,"价格":book_price}

# 请求体参数


from  pydantic import BaseModel
# 定义类型
class User(BaseModel):

    user:str
    password:str

# note 请求体参数
@app.post("/login")
async def user_login(user:User): # 类型注解

    return {"user":user}



#需求:设计接口新增图书，图书信息包含:书名、作者、出版社、售价

@app.post("/append_book")
async def append_book(
        book_name=Query(description="书名"),
        Author=Query(description="作者"),
        Publisher=Query(description="出版社"),
        price=Query(description="售价")
):
    return {"book_name":book_name,"Author":Author,"Publisher":Publisher,"price":price}

from pydantic import Field

# 请求体参数带函数注解


class User(BaseModel):
    user:str =Field(default="张三",description="用户名,长度限制3~10",min_length=3,max_length=10)
    password:str  =Field(...,description="密码,长度限制3~10",min_length=3,max_length=10)
@app.post("/login2")
async def user_login2(user: User):
    # 安全建议：不要返回密码
    return {"user": user.user, "status": "login success"}

# note 返回内容
from fastapi.responses import HTMLResponse,FileResponse
# 返回HTML页面
@app.get("/html",response_class=HTMLResponse)
async def read_root():
    return """
    <html>
        <head>
            <title>My HTML page</title>
        </head>
        <body>
            <h1>Hello, World!</h1> # 标题
            <p>This is an HTML page.</p>
        </body>
    </html>
    """
# 返回文件内容
@app.get("/file")
async def get_file():
    file_path=r"C:\User\USER\Pictures\myplot.png"
    return FileResponse(file_path)


# 自定义响应格式
# 通过下述方法可以自定义json返回的内容格式,以此进行内容格式约束

class News(BaseModel):
    news_number: int=Field(...,description="书籍编号")
    news_title:str=Field(default="完美世界",description="书籍名称")
    news_type:str=Field(default="小说",description="书籍类型")


@app.get("/news/{news_number}",response_model=News)
async def get_news(news_number:int):
    return { # 错误写法 :"news_number":f'书籍编号为{news_number}',这种写法会报错,因为news_number返回的对象为int类型,这样写只会返回字符串
            "news_number":news_number,
            "news_title":"《遮天》","news_type":"小说"}


# 异常处理
from fastapi import HTTPException

@app.get("/news_e/{news_number}")
async def get_news_e(news_number:int):
    if news_number>100:
        raise HTTPException(status_code=404,detail="书籍编号超过100")
    return {
            "news_number":news_number
          }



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

# --- 数据库配置 ---
# 建议将 URL 放在环境变量中，这里为了演示方便保留
ASYNC_DATABASE_URL = os.environ['ASYNC_DATABASE_URL']

# 创建异步引擎
async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=True  # 输出 SQL 日志，生产环境建议设为 False
)

# 创建异步会话工厂 (用于后续的增删改查操作)
async_session_factory = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession, # 指定会话类型
    expire_on_commit=False # 设置为False时，事务提交后对象不会过期，仍可访问其属性而不触发数据库查询
)


# --- 模型定义 ---

class Base(DeclarativeBase):
    # 修正：添加 onupdate 参数以支持更新时自动刷新时间
    create_time: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), comment="创建时间")
    update_time: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now(),
                                                  comment="更新时间")


class Book(Base):
    __tablename__ = "book"

    id: Mapped[int] = mapped_column(primary_key=True, comment='书籍编号')
    book_name: Mapped[str] = mapped_column(String(255), comment="书名")
    auther: Mapped[str] = mapped_column(String(255), comment="作者")
    price: Mapped[float] = mapped_column(Float(precision=16), comment="价格")
    publish: Mapped[str] = mapped_column(String(255), comment="出版社")


# --- 生命周期管理 (FastAPI 启动与关闭) ---

# 定义 lifespan 函数
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    # 启动时执行：建表
    # 注意：在生产环境中，通常使用 Alembic 进行数据库迁移，而不是直接代码建表
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("数据库表创建/检查完成")

    yield  # 应用运行期间在此挂起

    # 关闭时执行：释放引擎连接
    await async_engine.dispose()
    print("数据库连接已关闭")


# 将 lifespan 传递给 FastAPI
app = FastAPI(lifespan=lifespan)


# --- 路由 ---

@app.get("/")
async def root():
    return {'message': "hello world"}


# 如果你想测试数据库连接，可以添加一个简单的路由
@app.get("/books")
async def get_books():
    async with async_session_factory() as session:
        # 示例：使用 SQLAlchemy 2.0 风格查询
        from sqlalchemy import select
        statement = select(Book)
        result = await session.execute(statement)
        books = result.scalars().all()
        return {"books": books}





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
    # result = await db.execute(statement) # 返回ORM 对象
    # books = result.scalars().all() # 查询全部
    # 查询单条
    # book= result.scalars().first() # 获取单条数据
    # print(book)
    #book =result.get
    book =await db.get(Book,3) # Book 类的表,主键:3

    return {"result":book}

# 条件查询
# 查询书籍信息
@app.get("/book/bookname")
async def query_book_name(db: AsyncSession = Depends(get_databases),book_name:str = Query(default='西游记')):
    # 查询三国演义的书籍
    statement = select(Book).where( Book.book_name==book_name)

    #执行查询语句
    result = await db.execute(statement) # 返回ORM 对象

    book= result.scalars().one_or_none() # 获取单条数据
    print(book)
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

# 新增数据
# 需求:用户输入图书信息(*id,书名,作者,价格,出版社)-> 新增
# 用户输入参数 --> 请求体参数

from pydantic import BaseModel # 导入基类

# 构建一个类用于新增书籍数据

class BookBase(BaseModel): # 此类继承基类
    id:int
    book_name:str
    auther:str
    price:float
    publish:str


# 构造请求体
@app.post("/book/add_book")
async def book_add(book:BookBase,db:AsyncSession=Depends(get_databases)):
    # 获取ORM 对象
    book_obj=Book(**book.__dict__)
    db.add(book_obj)
    await  db.commit()
    return book_obj





# 更新数据

# 创建更新的类用于更新数据
class Updata_book(BaseModel):
    id:int
    book_name: str
    auther: str
    price: float
    publish: str






@app.put("/book/update_book/{id}")
async def update_book(id:int,data:Updata_book,db:AsyncSession=Depends(get_databases)):

    # 执行查询语句
    statement= select(Book).where(Book.id==id)

    result = await db.execute(statement)
    # 返回查询结果:ORM对象
    book = result.scalars().first()
    if book is None:
        raise HTTPException(status_code=404,detail='not find book')

    # 更新数据
    book.book_name=data.book_name
    book.auther=data.auther
    book.price = data.price
    book.publish= data.publish

    # 提交
    await db.commit()
    return book






