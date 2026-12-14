from  fastapi import APIRouter
from sqlalchemy.orm import DeclarativeBase, Mapped,MappedColumn
#导入数据类型
from sqlalchemy import Integer,String,Column,DateTime
from datetime import datetime


# 建立模型类

class Base(DeclarativeBase): # 继承数据库基类
    created_at :Mapped[datetime]=MappedColumn(DateTime,default=datetime.now(),comment="创建时间")
    updated_at :Mapped[datetime]=MappedColumn(DateTime,default=datetime.now(),comment="更新时间")



# 建立数据库模型对应的表类
class Category(Base):
    __tablename__ = "news_category"

    id:Mapped[int]=MappedColumn(Integer,primary_key=True,nullable=False,comment="分类id")
    name:Mapped[str]=MappedColumn(String(50),nullable=False,comment="分类名称")

    sort_order:Mapped[int]=MappedColumn(Integer,nullable=False,comment="排序")

    def __repr__(self): # 打印对象的时候显示
        return f"Category(id={self.id},name={self.name},sort_order={self.sort_order})"



class News(Base):
    __tablename__ = "news"

    id:Mapped[int]=MappedColumn(Integer,primary_key=True,nullable=False,comment="新闻id")
    title:Mapped[str]=MappedColumn(String,nullable=False,comment="新闻标题")
    description:Mapped[str]=MappedColumn(String,nullable=False,comment="新闻描述")
    content:Mapped[str]=MappedColumn(String,nullable=False,comment="新闻内容")
    image:Mapped[str]=MappedColumn(String(500),nullable=False,comment="图片")
    category_id:Mapped[int]=MappedColumn(Integer,nullable=False,comment="新闻分类id")
    author:Mapped[str]=MappedColumn(String(50),nullable=False,comment="作者")
    views:Mapped[int]=MappedColumn(Integer,nullable=False,comment="浏览量")
    publish_time:Mapped[datetime]=MappedColumn(DateTime,nullable=False,comment="发布时间")

    def __repr__(self): # 打印对象的时候显示
        return f"News(id={self.id},title={self.title},description={self.description},content={self.content},category_id={self.category_id},author={self.author},views={self.views},publish_time={self.publish_time})"






class Up_Data_News(Base):
    __tablename__ = "up_data_news"

    # 使用 Mapped[] 和 mapped_column
    id: Mapped[int] = MappedColumn(primary_key=True, index=True)
    title: Mapped[str] = MappedColumn(String(50))



