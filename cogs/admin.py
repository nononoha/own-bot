"""管理与审核命令：踢人、封禁、清屏、慢速模式。

需要机器人在服务器中拥有对应权限，且执行者具备相应权限。
"""

import discord
from discord import app_commands
from discord.ext import commands


class Admin(commands.Cog):
    """服务器管理相关命令。"""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="kick", description="踢出指定成员")
    @app_commands.describe(member="要踢出的成员", reason="原因（可选）")
    @app_commands.default_permissions(kick_members=True)
    @app_commands.checks.bot_has_permissions(kick_members=True)
    async def kick(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: str = "未提供原因",
    ) -> None:
        await member.kick(reason=reason)
        await interaction.response.send_message(
            f"已踢出 {member.mention}，原因：{reason}", ephemeral=True
        )

    @app_commands.command(name="ban", description="封禁指定成员")
    @app_commands.describe(member="要封禁的成员", reason="原因（可选）")
    @app_commands.default_permissions(ban_members=True)
    @app_commands.checks.bot_has_permissions(ban_members=True)
    async def ban(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: str = "未提供原因",
    ) -> None:
        await member.ban(reason=reason)
        await interaction.response.send_message(
            f"已封禁 {member.mention}，原因：{reason}", ephemeral=True
        )

    @app_commands.command(name="purge", description="批量删除消息（1-100 条）")
    @app_commands.describe(amount="要删除的消息数量")
    @app_commands.default_permissions(manage_messages=True)
    @app_commands.checks.bot_has_permissions(manage_messages=True)
    async def purge(self, interaction: discord.Interaction, amount: app_commands.Range[int, 1, 100]) -> None:
        channel = interaction.channel
        if not isinstance(channel, discord.TextChannel):
            await interaction.response.send_message("该命令只能在文字频道使用。", ephemeral=True)
            return
        await interaction.response.defer(ephemeral=True)
        deleted = await channel.purge(limit=amount)
        await interaction.followup.send(f"已删除 {len(deleted)} 条消息。", ephemeral=True)

    @app_commands.command(name="slowmode", description="设置频道慢速模式（秒，0 为关闭）")
    @app_commands.describe(seconds="慢速间隔秒数")
    @app_commands.default_permissions(manage_channels=True)
    @app_commands.checks.bot_has_permissions(manage_channels=True)
    async def slowmode(
        self, interaction: discord.Interaction, seconds: app_commands.Range[int, 0, 21600]
    ) -> None:
        channel = interaction.channel
        if not isinstance(channel, discord.TextChannel):
            await interaction.response.send_message("该命令只能在文字频道使用。", ephemeral=True)
            return
        await channel.edit(slowmode_delay=seconds)
        msg = "已关闭慢速模式。" if seconds == 0 else f"慢速模式已设为 {seconds} 秒。"
        await interaction.response.send_message(msg, ephemeral=True)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Admin(bot))
