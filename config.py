"""配置加载模块。

所有配置均从环境变量读取（通过 .env 文件注入），
避免把 Token 等敏感信息写死在代码里。
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# 显式指定 .env 路径，保证从任意工作目录启动都能读到
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _get_int(name: str) -> int | None:
    """读取可选整数型环境变量，空值返回 None。"""
    raw = os.getenv(name, "").strip()
    if not raw:
        return None
    try:
        return int(raw)
    except ValueError:
        return None


# 必填：机器人 Token
TOKEN: str | None = os.getenv("DISCORD_TOKEN")

# 可选：开发期只同步到指定服务器，命令生效更快
GUILD_ID: int | None = _get_int("GUILD_ID")

# 传统前缀命令的前缀
PREFIX: str = os.getenv("PREFIX", "!").strip() or "!"
