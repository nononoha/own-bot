"""Discord 机器人入口。

结构说明：
- bot.py        入口，负责启动与加载 cog
- config.py     环境变量配置
- cogs/         每个文件一个功能模块，加功能只需新增 cog 文件

新增功能的方式：
1. 在 cogs/ 下新建 xxx.py
2. 定义 class Xxx(commands.Cog) 并在 setup() 里 add_cog
3. 重启机器人即可自动加载
"""

import asyncio
import logging
from pathlib import Path

import discord
from discord.ext import commands

import config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
log = logging.getLogger("bot")

COGS_DIR = Path(__file__).resolve().parent / "cogs"


class OfficeBot(commands.Bot):
    """机器人主体，继承 commands.Bot 以便使用 Cog 体系。"""

    def __init__(self) -> None:
        # 按需开启意图：服务器专属机器人通常需要成员与消息内容
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True

        super().__init__(
            command_prefix=commands.when_mentioned_or(config.PREFIX),
            intents=intents,
            help_command=None,  # 帮助命令由 general cog 自己实现
        )

    async def setup_hook(self) -> None:
        """启动时自动加载 cogs/ 下所有模块并同步斜杠命令。"""
        for path in sorted(COGS_DIR.glob("*.py")):
            if path.name.startswith("_"):
                continue
            ext = f"cogs.{path.stem}"
            try:
                await self.load_extension(ext)
                log.info("已加载扩展: %s", ext)
            except Exception:
                log.exception("加载扩展失败: %s", ext)

        # 同步斜杠命令
        try:
            if config.GUILD_ID:
                guild = discord.Object(id=config.GUILD_ID)
                self.tree.copy_global_to(guild=guild)
                synced = await self.tree.sync(guild=guild)
                log.info("已同步 %d 条命令到服务器 %s", len(synced), config.GUILD_ID)
            else:
                synced = await self.tree.sync()
                log.info("已同步 %d 条全局命令（全局生效可能需要数分钟）", len(synced))
        except Exception:
            log.exception("同步斜杠命令失败")

    async def on_ready(self) -> None:
        log.info("机器人已上线: %s (ID: %s)", self.user, self.user.id if self.user else "?")
        log.info("已加入 %d 个服务器", len(self.guilds))
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching, name="本服务器的指令"
            )
        )

    async def on_command_error(self, ctx: commands.Context, error: Exception) -> None:
        """前缀命令的兜底错误处理。"""
        if isinstance(error, commands.CommandNotFound):
            return
        if isinstance(error, commands.MissingPermissions):
            await ctx.reply("你没有执行该命令的权限。", mention_author=False)
            return
        log.exception("命令执行出错", exc_info=error)
        await ctx.reply(f"出错了：{error}", mention_author=False)


async def main() -> None:
    if not config.TOKEN:
        raise SystemExit(
            "未找到 DISCORD_TOKEN。请复制 .env.example 为 .env 并填入机器人 Token。"
        )

    async with OfficeBot() as bot:
        await bot.start(config.TOKEN)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log.info("收到中断，正在退出……")
