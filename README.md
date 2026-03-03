# kosmos: 微软 Outlook OLM 邮件存档浏览器

一个基于 Django 搭建的本地系统，用于查看、检索从 Mac 版 Microsoft Outlook 导出的 OLM 邮件存档文件。

## 💡 特性 (New)

- **动态检索 (Dynamic Loading)**: 针对超大 OLM 文件进行了深度优化。数据库中仅存储邮件元数据（主题、日期、发件人等），正文和附件仅在查看详情时从 OLM 压缩包中实时解析。
- **快速导入**: 显著降低了磁盘占用和初始解析时间，数十 GB 的 OLM 文件也能迅速索引完成。
- **uv 包管理**: 使用最新的 Python 包管理工具 `uv`，提供极速的环境初始化和依赖同步。

## 🛠️ 环境准备

项目使用 [uv](https://github.com/astral-sh/uv) 进行管理。

1. **安装 uv**:
   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```
2. **安装依赖并同步环境**:
   ```powershell
   uv sync
   ```
3. **数据库初始化**:
   ```powershell
   uv run manage.py migrate
   ```

## 🚀 启动项目

项目依赖 Redis 作为 Celery 的消息队列（Message Broker），请确保 Redis 已启动。

- **一键启动 (Web + Worker)**:
  ```powershell
  .\start_all.ps1
  ```
- **单独启动 Web**:
  ```powershell
  .\start_web.ps1
  ```
- **单独启动 Worker**:
  ```powershell
  .\start_worker.ps1
  ```

## 📥 导入 OLM 文件

在 Django 管理后台 (`http://127.0.0.1:8000/admin/`) 或通过 Shell 触发：

```python
from outlook.tasks import parse_olm
parse_olm("路径/到/你的/存档.olm", fast_mode=True)
```

## 📖 背景

由于 Mac 版 Outlook 无法灵活指定存储位置，对于 128G SSD 的老款 Mac 极不友好。将邮件导出为 OLM 存储到外置硬盘是唯一的出路，但微软官方并未提供 OLM 浏览工具。本项目通过解析 OLM 内部的 XML Schema 实现了本地化的邮件归档浏览方案。

## 许可

MIT
