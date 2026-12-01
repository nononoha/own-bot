"""通用命令：ping、help、服务器信息。

这是一个示例 cog，演示斜杠命令与前缀命令的写法。
新增功能时照着这个文件的模式写即可。
"""

import time

import discord
from discord import app_commands
from discord.ext import commands


class General(commands.Cog):
    """基础通用命令。"""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    # ---------- 斜杠命令 ----------

    @app_commands.command(name="ping", description="测试机器人延迟")
    async def ping(self, interaction: discord.Interaction) -> None:
        start = time.perf_counter()
        await interaction.response.send_message("Pong!")
        elapsed = (time.perf_counter() - start) * 1000
        await interaction.edit_original_response(
            content=f"Pong! 往返延迟 **{elapsed:.0f} ms** ｜ WebSocket **{self.bot.latency * 1000:.0f} ms**"
        )

    @app_commands.command(name="serverinfo", description="查看当前服务器信息")
    async def serverinfo(self, interaction: discord.Interaction) -> None:
        guild = interaction.guild
        if guild is None:
            await interaction.response.send_message("该命令只能在服务器内使用。", ephemeral=True)
            return

        embed = discord.Embed(title=guild.name, color=discord.Color.blurple())
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        embed.add_field(name="服务器 ID", value=str(guild.id), inline=True)
        embed.add_field(name="成员数", value=str(guild.member_count), inline=True)
        embed.add_field(name="所有者", value=str(guild.owner) if guild.owner else "未知", inline=True)
        embed.add_field(name="创建时间", value=discord.utils.format_dt(guild.created_at, "D"), inline=True)
        embed.add_field(name="频道数", value=str(len(guild.channels)), inline=True)
        embed.add_field(name="角色数", value=str(len(guild.roles)), inline=True)
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="help", description="查看可用命令")
    async def help_cmd(self, interaction: discord.Interaction) -> None:
        embed = discord.Embed(
            title="命令列表",
            description="以下是当前可用的斜杠命令：",
            color=discord.Color.green(),
        )
        # 按 cog 分组列出斜杠命令
        for cog_name, cog in self.bot.cogs.items():
            cmds = [
                f"`/{c.name}` — {c.description}"
                for c in self.bot.tree.get_commands()
                if getattr(c, "binding", None) and c.binding is cog
            ]
            if cmds:
                embed.add_field(name=cog_name, value="\n".join(cmds), inline=False)
        if not embed.fields:
            embed.description = "暂无可用命令。"
        await interaction.response.send_message(embed=embed)

    # ---------- 前缀命令示例 ----------

    @commands.command(name="ping")
    async def ping_prefix(self, ctx: commands.Context) -> None:
        await ctx.reply(f"Pong! WebSocket {self.bot.latency * 1000:.0f} ms", mention_author=False)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(General(bot))
