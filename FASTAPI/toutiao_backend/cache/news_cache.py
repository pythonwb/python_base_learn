# 存放新闻缓存相关的方法:新闻分类的读取和写入
from config.cache_conf import get_json_cache,set_cache
from typing import List, Dict, Any, Optional

CATEGORISES_KEY="news:categorise"
NEWS_KEY_PREFIX="news_list:"
NEWS_DETAIL_KEY_PREFIX="news_detail:"
# 获取新闻分类缓存
async def get_cache_categorise():
    return await get_json_cache(CATEGORISES_KEY)


# 写入新闻分类缓存:缓存的数据，过期时间
# 分类、配置 7200;列表:600;详情:1800;验证码:120 ,数据越稳定，缓存越持久

async def set_cache_categorise(data:List[Dict[str,Any]]):
    await set_cache(CATEGORISES_KEY,data, 7200)


# 新闻列表缓存

# 设置新闻列表缓存
async def set_cache_new_list(categorise_id: Optional[int],
                             page: int,
                             page_size: int,
                             news_list: List[Dict[str, Any]],
                             expire: int = 600
                             ):
    key=f"{NEWS_KEY_PREFIX}{categorise_id}:{page},{page_size}"

    await set_cache(key,news_list,expire)


# 获取新闻列表缓存
async def get_cache_new_list(categorise_id: Optional[int],
                             page: int,
                             page_size: int):
    key=f"{NEWS_KEY_PREFIX}{categorise_id}:{page},{page_size}"
    return await get_json_cache(key)


# 新闻详情缓存
# 设置新闻详情缓存
async def set_cache_new_detail(news_id: int, news_detail: Dict[str, Any], expire: int = 1800):
    key=f"{NEWS_DETAIL_KEY_PREFIX}{news_id}"
    await set_cache(key,news_detail,expire)

# 获取新闻详情缓存
async def get_cache_new_detail(news_id: int):
    key=f"{NEWS_DETAIL_KEY_PREFIX}{news_id}"
    return await get_json_cache(key)





