from sqlalchemy import select,func,update
from sqlalchemy.ext.asyncio import AsyncSession
from models.news import Category,News,Up_Data_News
from fastapi import HTTPException


# 获取新闻分类
# 数据库查询
async def get_news_category(skip:int ,limit:int,db:AsyncSession):

    """
    异步获取新闻分类列表的函数

    参数:
        skip (int): 跳过的记录数，用于分页
        limit (int): 每页显示的最大记录数，用于分页
        db (AsyncSession): 异步数据库会话对象，用于执行数据库操作

    返回:
        list: 包含所有匹配的分类对象的列表
    """
    # 查询语句 - 使用SQLAlchemy的select语句创建查询，选择Category表中的记录，并设置分页参数
    query = select(Category).offset(skip).limit(limit)
    # 执行查询 - 使用数据库会话对象执行查询语句
    result = await db.execute(query)
    # 获取查询结果 - 使用scalars().all()获取所有查询结果的标量值（即Category对象）
    return result.scalars().all()


async  def get_news_list(category_id:int,skip:int ,limit:int,db:AsyncSession):

    """
    根据分类ID获取新闻列表

    Args:
        category_id (int): 新闻分类ID
        skip (int): 跳过的记录数，用于分页
        limit (int): 每页显示的记录数，用于分页
        db (AsyncSession): 数据库会话对象

    Returns:
        List[News]: 返回指定分类的新闻列表
    """
    # 查询语句：从News表中查询数据，设置跳过数量和限制数量，并按分类ID筛选
    query = select(News).offset(skip).limit(limit).where(News.category_id== category_id)
    # 执行查询：使用数据库会话执行查询语句
    result = await db.execute(query)
    # 获取查询结果：将查询结果转换为News对象列表并返回
    return result.scalars().all()




async def get_news_count(db:AsyncSession,category_id:int):
    # 查询语句
    query = select(func.count(News.id)).where(News.category_id == category_id)
    # 执行查询
    result = await db.execute(query)
    # 获取查询结果
    return result.scalar_one()  # 只能有一个结果



async def get_news_detail(news_id:int,db:AsyncSession):
    stmt = select(News).where(News.id==news_id)
    result= await db.execute(stmt)
    cur_new=result.scalars().first()
    if cur_new is None:
        raise HTTPException(status_code=404, detail='not find book')

    return cur_new


async def get_release_news(news_id:int,db:AsyncSession,limit:int=5):
    # 获取目标新闻
    stmt = select(News).where(News.id==news_id)
    result= await db.execute(stmt)
    cur_new=result.scalars().first()
    if cur_new is None:
        raise HTTPException(status_code=404, detail='not find book')
    # 相关新闻
    stmt_2=(select(News).order_by(News.views.desc(),News.publish_time.desc()) # 按浏览量降序排序，如果浏览量相同则按发布时间降序排序
            .where(News.id!=news_id,News.id != news_id,News.category_id == cur_new.category_id).limit(limit))
    result =await db.execute(stmt_2)
    release_content=result.scalars().all()
    # 只返回需要的字段
    release_news=[{ "id": cur_new.id,
            "title": cur_new.title,
            "content": cur_new.content,
            "image": "null",  # 如果模型中有image字段，应使用cur_new.image
            "author": cur_new.author,
            "publishTime": cur_new.publish_time,
            "categoryId": cur_new.category_id,} for cur_new in release_content ]
    return release_news


# 更新数据
async def up_date_new_views(news_id: int, data: Up_Data_News, db: AsyncSession):
    """更新新闻浏览量"""
    stmt = select(News).where(News.id == news_id)
    result = await db.execute(stmt)
    cur_new = result.scalars().first()
    if cur_new is None:
        raise HTTPException(status_code=404, detail='News not found')

    # 更新新闻浏览量
    cur_new.views = data.views + 1
    await db.commit()  # 提交更改到数据库
    return cur_new


async def increase_news_views(news_id: int, db: AsyncSession):
    """增加新闻浏览量"""
    stmt = update(News).where(News.id == news_id).values(views=News.views + 1)
    result = await db.execute(stmt)
    await db.commit()
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail='News not found')
    return result.rowcount
