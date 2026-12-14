import redis.asyncio as redis
import json
from typing import Any
REDIS_HOST="localhost"
REDIS_PORT=6379
REDIS_DB=0

# 创建连接对象
redis = redis.Redis(
    host=REDIS_HOST,  # redis服务器地址
    port=REDIS_PORT,  # redis服务器端口
    db=REDIS_DB,  # redis数据库索引号
    decode_responses=True  # 默认返回bytes类型，设置成True返回str类型
)

# 设置缓存,读取字符串|列表|字典

# 读取字符串
async def get_str_cache(key):
    try:
        return await redis.get(key)
    except Exception as e:
        print(f'获取缓存失败:{e}')
        return None


# 读取列表字典
async def get_json_cache(key):
    try:
        data =await redis.get(key)
        return json.loads(data)
    except Exception as e:
        print(f'获取JSON缓存失败:{e}')
        return None

# 设置缓存
async def set_cache(key:str, value:Any, expire:int = 3600):
    try:
        if isinstance(value,(list,dict)):
            # 转为字符串再存
            value=json.dumps(value,ensure_ascii=False)
            # 中文正常保存
        await redis.set(key,value , ex=expire)
        return True
    except Exception as e:
        print(f'设置缓存失败:{e}')

