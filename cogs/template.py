"""示例：自定义功能 cog 模板。

想加新功能时，复制本文件改成你需要的名字，然后按注释修改即可。
机器人启动时会自动加载 cogs/ 下所有模块，无需改入口文件。
"""

import discord
from discord import app_commands
from discord.ext import commands


class Template(commands.Cog):
    """功能模板（示例命令）。"""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="hello", description="示例：向你打招呼")
    async def hello(self, interaction: discord.Interaction) -> None:
        await interaction.response.send_message(f"你好，{interaction.user.mention}！")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Template(bot))
