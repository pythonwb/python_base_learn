from sqlalchemy.orm import DeclarativeBase, Mapped,MappedColumn
#导入数据类型
from sqlalchemy import Integer, String, DateTime, Index, ForeignKey
from datetime import datetime
from typing import Optional

# 创建基类
class Base(DeclarativeBase): # 继承数据库基类
    created_at :Mapped[datetime]=MappedColumn(DateTime,default=datetime.now,comment="创建时间")
    updated_at :Mapped[datetime]=MappedColumn(DateTime,default=datetime.now,onupdate=datetime.now,comment="更新时间")


class User(Base):
    __tablename__ = "user"
    # 创建索引
    __table_args__ =(
        Index("idx_User_name", "username"),
        Index("idx_User_phone", "phone")
    )

    id :Mapped[int] = MappedColumn(Integer, primary_key=True,comment="用户id")
    username :Mapped[str] = MappedColumn(String(50),comment="用户名")
    password :Mapped[str] = MappedColumn(String(255),comment="密码")
    nickname :Mapped[Optional[str]] = MappedColumn(String(50),nullable=True,comment="昵称")
    avatar :Mapped[Optional[str]] = MappedColumn(String(255),nullable=True,comment="头像")
    gender :Mapped[Optional[str]] = MappedColumn(String(50),nullable=True,comment="性别")
    bio:Mapped[Optional[str]] = MappedColumn(String(500),nullable=True,comment="个人简介")
    phone :Mapped[Optional[str]] = MappedColumn(String(20),nullable=True,comment="手机号")
    created_at :Mapped[datetime] = MappedColumn(DateTime,default=datetime.now,comment="创建时间")
    updated_at :Mapped[datetime] = MappedColumn(DateTime,default=datetime.now,onupdate=datetime.now,comment="更新时间")


class UserToken(Base):
    __tablename__ = 'user_token'
    __table_args__ = (
        Index('token_unique','token'),
        Index('fk_token_user_idx','user_id')
                      )
    id:Mapped[int]=MappedColumn(Integer,primary_key=True,autoincrement=True,comment='令牌ID')
    user_id:Mapped[int]=MappedColumn(Integer,ForeignKey(User.id),nullable=False,comment='用户ID')
    token:Mapped[str]=MappedColumn(String(255),unique=True,nullable=False,comment='令牌值')
    expires_at:Mapped[datetime]=MappedColumn(DateTime,nullable=False,comment='过期时间')
    created_at:Mapped[datetime]=MappedColumn(DateTime,default=datetime.now,comment="创建时间")


