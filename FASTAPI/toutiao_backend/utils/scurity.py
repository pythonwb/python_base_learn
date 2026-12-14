# 导入 passlib 库中的 CryptContext 类，用于管理多种密码哈希方案
from passlib.context import CryptContext

# 创建一个 CryptContext 实例，用于后续的密码哈希和验证操作
# schemes=["bcrypt"]：指定使用 bcrypt 算法作为哈希方案
# deprecated="auto"：自动管理已废弃的哈希方案，允许无缝升级密码哈希
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """
    对明文密码进行哈希处理，返回哈希后的字符串。

    参数:
        password: 用户输入的原始明文密码（str 类型）。

    返回:
        经过 bcrypt 算法哈希后的密码字符串（str 类型）。

    注意:
        bcrypt 算法内部最多处理 72 字节的输入，超过部分会被截断。
        这里手动截断至前 72 个字符，避免因不同实现行为不一致导致的验证问题。
    """
    # bcrypt 只能处理 72 字节的密码，这里显式截断以保证行为可控
    # 使用 [:72] 切片，如果密码长度不足 72 则取全部，超过则只取前 72 个字符
    truncated_password = password[:72]

    # 调用 pwd_context.hash() 方法生成哈希值
    # 该方法会自动生成随机盐值（salt）并与密码结合，产生最终的 bcrypt 哈希字符串
    hashed = pwd_context.hash(truncated_password)

    # 将哈希后的密码字符串返回给调用者（通常用于存入数据库）
    return hashed


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    验证明文密码是否与之前存储的哈希密码匹配。

    参数:
        plain_password: 用户登录时输入的原始明文密码（str 类型）。
        hashed_password: 数据库中存储的、经过 bcrypt 哈希后的密码字符串（str 类型）。

    返回:
        bool: 如果密码匹配返回 True，否则返回 False。

    注意:
        为了与 hash_password 保持一致，同样对明文密码进行 [:72] 截断处理。
    """
    # 对明文密码进行相同的 72 字节截断，确保与哈希时的输入一致
    truncated_password = plain_password[:72]

    # 调用 pwd_context.verify() 方法进行验证
    # 该方法内部会从 hashed_password 中提取盐值，对 truncated_password 进行哈希，
    # 然后将计算结果与 hashed_password 比较，返回布尔值
    is_match = pwd_context.verify(truncated_password, hashed_password)

    # 返回验证结果
    return is_match