import os
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker,AsyncSession,async_session

# 数据库配置
ASYNC_DATABASES_UPL = os.environ['ASYNC_DATABASE_URL']

# 创建异步引擎
async_engine = create_async_engine(url=ASYNC_DATABASES_UPL,echo=True)

# 创建异步会话工厂
async_session_factory = async_sessionmaker(bind=async_engine,class_=AsyncSession,expire_on_commit=False)



async  def get_databases():
    """
    异步获取数据库会话的生成器函数
    使用会话工厂创建会话，并处理会话的提交、回滚和关闭操作
    """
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