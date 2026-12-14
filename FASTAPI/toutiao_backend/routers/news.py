from datetime import datetime
from crud import news,news_cache
from fastapi import APIRouter, Depends, Query
from config.db_config import get_databases
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, MappedColumn
# 导入数据类型

# 创建模块化实例
# prefix 路由前缀
# tag 分组标签
router = APIRouter(prefix="/api/news", tags=["news"])


# 接口实现流程
# 1.定义模块化路由 -> API 接口规范文档
# 2.定义模型类->数据库表 参考数据库设计文档
# 3. 在crud的目录下封装好操作数据库的方法
# 4.在路由函数里调用 crud 封装好的方法响应结果


@router.get("/categories")
async def get_categorise(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_databases)):
    # 调用数据库查询方法
    data = await news_cache.get_news_category(skip, limit, db)

    return {
        "code": 200,
        "message": "获取分类成功",
        "data": data

    }


@router.get("/list")
async def get_news_list(category_id: int = Query(description="分类id", alias="categoryId"),
                        page: int = Query(default=1, description="页码,默认为1"),
                        pagesize: int = Query(default=10, description="每页显示的新闻数量,最大值为100,默认为10",
                                              le=100),
                        db: AsyncSession = Depends(get_databases)
                        ):
    # 调用数据库查询方法
    offset = (page - 1) * pagesize
    news_list = await news_cache.get_news_list(category_id, offset, pagesize, db)
    total = await news.get_news_count(db, category_id)
    # 计算总页数（向上取整）
    total_pages = (total + pagesize - 1) // pagesize

    # 判断是否有更多页
    has_more = page < total_pages

    return {
        "code": 200,
        "message": "success",
        "data": {
            "list": news_list,

            "total": total,

            "hasMore": has_more
        }
    }


@router.get("/detail")
async def get_news_detail(
        news_id: int = Query(..., alias="id"),
        db: AsyncSession = Depends(get_databases)
):
    # 获取新闻详情
    cur_new = await news_cache.get_news_detail(news_id, db)

    # 获取相关新闻
    related_news = await news.get_release_news(news_id, db)

    # 更新浏览量
    await news.increase_news_views(news_id,db)

    return {
        "code": 200,
        "message": "success",
        "data": {
            "id": cur_new.id,
            "title": cur_new.title,
            "content": cur_new.content,
            "image": "null",  # 如果模型中有image字段，应使用cur_new.image
            "author": cur_new.author,
            "publishTime": cur_new.publish_time,
            "categoryId": cur_new.category_id,
            "views": cur_new.views + 1,  # 返回更新后的浏览量
            "relatedNews": related_news
        }
    }

