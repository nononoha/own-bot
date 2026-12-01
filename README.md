# Discord 服务器机器人

基于 **Python + discord.py** 的服务器专属机器人骨架，采用 Cog 模块化结构，方便按需加功能。

## 功能

- 斜杠命令 + 传统前缀命令双支持
- 自动加载 `cogs/` 下所有模块
- 开发期可只同步到指定服务器（命令秒生效）
- 内置基础命令：`/ping` `/help` `/serverinfo`
- 内置管理命令：`/kick` `/ban` `/purge` `/slowmode`

## 快速开始

### 1. 创建机器人

1. 打开 [Discord Developer Portal](https://discord.com/developers/applications) → New Application
2. 左侧 **Bot** → Reset Token，复制 Token
3. 同一页打开 **MESSAGE CONTENT INTENT** 与 **SERVER MEMBERS INTENT**（本骨架需要）
4. 左侧 **OAuth2 → URL Generator**，勾选 `bot` + `applications.commands`，权限按需勾选后邀请进你的服务器

### 2. 配置

```bash
cp .env.example .env
# 编辑 .env，填入 DISCORD_TOKEN；开发期建议同时填 GUILD_ID
```

### 3. 安装与运行

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python bot.py
```

看到日志 `机器人已上线` 即成功。

## 目录结构

```
discord-bot/
├── bot.py            # 入口：启动、加载 cog、同步命令
├── config.py         # 环境变量配置
├── requirements.txt
├── .env.example
├── .gitignore
└── cogs/
    ├── general.py    # 通用命令（ping/help/serverinfo）
    ├── admin.py      # 管理命令（kick/ban/purge/slowmode）
    └── template.py   # 新增功能模板
```

## 怎么加新功能

1. 复制 `cogs/template.py` 为 `cogs/你的功能.py`
2. 在类里用 `@app_commands.command(...)` 定义斜杠命令
3. 重启机器人，自动加载，无需改入口文件

> 需要数据库、定时任务、外部 API 时，把逻辑写进对应 cog 即可；跨 cog 共享的对象可挂在 `self.bot` 上。

## 常见问题

- **命令没出现**：填了 `GUILD_ID` 通常几秒生效；全局命令最多可能等 1 小时。可先重启一次。
- **机器人无响应**：检查是否开启了 MESSAGE CONTENT INTENT，以及机器人是否有频道发言权限。
- **权限报错**：确认机器人角色在服务器中的位置高于被操作成员，且拥有对应权限。
