# 导入Pydantic库中的BaseModel、Field和ConfigDict，用于数据模型定义和配置
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


# 用户请求模型类
# 用于接收客户端提交的用户登录或注册信息
class UserRequest(BaseModel):
    username: str  # 用户名
    password: str  # 密码



# user_info对应的类:基础类+Info类(id,用户名)
# 基础类
class UserInfoBase(BaseModel):
    """
    用户信息基础类模型
    """
    nickname:Optional[str]=Field(None,max_length=50,description="呢称")
    avatar:Optional[str]=Field(None,max_length=255,description="头像URL")
    gender:Optional[str]=Field(None,max_length=10,description='性别')
    bio:Optional[str]=Field(None,max_length=500,description='个人简介')


# 用于返回用户的基本信息
class UserInfoResponse(UserInfoBase):
    # 定义用户ID字段，类型为整数
    id:int
    # 定义用户名字段，类型为字符串
    username:str

    # 模型类配置，使用ConfigDict进行配置
    # from_attributes=True表示允许从属性创建模型实例
    model_config=ConfigDict(from_attributes=True)



# 定义前端data 返回的数据类型
# 用户认证响应模型，用于返回登录成功后的token和用户信息
class UserAutheResponse(BaseModel):
    token: str  # 认证令牌，用于后续请求的身份验证
    user_info: UserInfoResponse = Field(..., alias='userInfo')  # 用户信息，使用alias将字段名从snake_case转换为camelCase以符合前端命名习惯

    # 模型类配置
    model_config = ConfigDict(
        populate_by_name=True,  # 允许使用别名或字段名进行数据填充
        from_attributes=True  # 允许从ORM模型对象(如SQLAlchemy)创建Pydantic模型实例
    )

#更新用户信息
class UserUpdateRequest(BaseModel):
    """
    用户信息更新请求模型类
    继承自BaseModel，用于定义用户更新信息的请求数据结构
    """
    nickname:Optional[str]=Field(None,max_length=50,description="呢称")  # 用户呢称，可选字符串类型，最大长度50
    avatar:Optional[str]=Field(None,max_length=255,description="头像URL")  # 用户头像URL，可选字符串类型，最大长度255
    gender:Optional[str]=Field(None,max_length=10,description='性别')  # 用户性别，可选字符串类型，最大长度10
    bio:Optional[str]=Field(None,max_length=500,description='个人简介')  # 用户个人简介，可选字符串类型，最大长度500
    phone:Optional[str]=Field(None,max_length=11,description='手机号')  # 用户手机号，可选字符串类型，最大长度11



class UserChangePasswordRequest(BaseModel):
    old_password:str = Field(...,alias='oldPassword',max_length=50,description="旧密码")
    new_password:str= Field(...,min_length=6,alias='newPassword',max_length=50,description="新密码")
