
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

