from fastapi.encoders import jsonable_encoder
from sqlalchemy import select,func,update
from sqlalchemy.ext.asyncio import AsyncSession

from cache.news_cache import get_cache_categorise, set_cache_categorise, get_cache_new_list, set_cache_new_list, \
    get_cache_new_detail, set_cache_new_detail
from models.news import Category,News,Up_Data_News
from fastapi import HTTPException
from schemas.base import NewsItemBase


# 获取新闻分类
# 数据库查询
async def get_news_category(skip:int ,limit:int,db:AsyncSession):

    """
    获取新闻分类列表的异步函数
    参数:
        skip: int - 跳过的记录数，用于分页
        limit: int - 限制返回的记录数，用于分页
        db: AsyncSession - 异步数据库会话对象
    返回:
        list - 包含新闻分类信息的列表
    功能:
        1. 首先尝试从缓存中获取分类数据
        2. 如果缓存中没有，则从数据库查询
        3. 将查询结果写入缓存
        4. 返回分类数据列表
    """
    # 先尝试从缓存中获取,如果缓存中没有则从数据库中获取
    cached_categorise =await get_cache_categorise()
    if cached_categorise is not None:
        return cached_categorise
    else:
        # 查询语句 - 使用SQLAlchemy的select语句创建查询，选择Category表中的记录，并设置分页参数
        query = select(Category).offset(skip).limit(limit)
        # 执行查询 - 使用数据库会话对象执行查询语句
        result = await db.execute(query)
        # 获取查询结果 - 使用scalars().all()获取所有查询结果的标量值（即Category对象）
        categorise = result.scalars().all() #ORM 对象列表

        # 写入缓存
        if categorise:
            # 将ORM对象转换为可序列化格式
            categorise = jsonable_encoder(categorise)

            await set_cache_categorise(categorise)


        return categorise


async  def get_news_list(category_id:int,skip:int ,limit:int,db:AsyncSession):
    # 先查缓存
    page=skip//limit+1
    cached_news =await get_cache_new_list(category_id,page,limit)
    if cached_news is not None:
        # 转为ORM对象返回给路由
        return [News(**news) for news in cached_news]
    else:

        # 查询之后写入缓存

        # 查询语句：从News表中查询数据，设置跳过数量和限制数量，并按分类ID筛选
        # 查询语句：从News表中查询数据，设置跳过数量和限制数量，并按分类ID筛选
        query = select(News).offset(skip).limit(limit).where(News.category_id== category_id)
        # 执行查询：使用数据库会话执行查询语句
        result = await db.execute(query)
        news_list =result.scalars().all()
        # 将查询结果写入缓存
        if news_list:
            # 将ORM对象转换为可序列化格式
            # 先把ORM转为pydantic类型再转为字典
            # 先通过model_validate从ORM对象中提取数据，然后通过model_dump将数据转换为字典
            news_data=[NewsItemBase.model_validate(item).model_dump(mode='json',by_alias=False)  for item in news_list] # by_alias=False 不使用别名,保存python风格命名,下划线命名

            await set_cache_new_list(category_id,page,limit,news_data)

        return news_list






async def get_news_count(db:AsyncSession,category_id:int):
    # 查询语句
    query = select(func.count(News.id)).where(News.category_id == category_id)
    # 执行查询
    result = await db.execute(query)
    # 获取查询结果
    return result.scalar_one()  # 只能有一个结果



async def get_news_detail(news_id:int,db:AsyncSession):
    # 先查缓存
    cached_news =await get_cache_new_detail(news_id)
    if cached_news is not None:
        # 转为ORM对象返回给路由
        return News(**cached_news)
    else:
        # 查询之后写入缓存
        stmt = select(News).where(News.id==news_id)
        result= await db.execute(stmt)
        cur_new=result.scalars().first()
        # 先判断数据库有没有
        if cur_new is None:
            raise HTTPException(
                status_code=404,
                detail='not find book'
            )
        # 将ORM对象转为pydantic类型再转为字典
        cur_new_cache= NewsItemBase.model_validate(cur_new).model_dump(mode='json',by_alias=False)

        await set_cache_new_detail(news_id,cur_new_cache)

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
