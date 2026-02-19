# Email-to-Podcast Skill

将邮件和新闻简报转换为播客音频。适合通勤收听。

## 功能

- 📧 监控 Gmail 邮件
- 🔍 自动抓取链接深度内容
- 🎙️ TTS 生成自然播客脚本
- ✂️ 自动切割长文本并合并
- 📤 发送到 WhatsApp/Signal

## 快速开始

### 1. 简单版本（无需 Gmail API）

```bash
cd ~/.openclaw/workspace/skills/email_podcast
python3 simple_podcast.py
```

### 2. 完整版本（需 Gmail API）

```bash
# 首次设置
python3 email_podcast.py --setup

# 配置完成后运行
python3 email_podcast.py
```

## 配置

编辑 `~/.config/email_podcast/config.json`:

```json
{
  "tts_provider": "elevenlabs",
  "elevenlabs_api_key": "your_key_here",
  "elevenlabs_voice_id": "21m00Tcm4TlvDq8ikWAM",
  "senders": ["newsletter@example.com"],
  "delivery": {
    "method": "whatsapp",
    "recipient": "+1234567890"
  }
}
```

## 工作流程

1. **邮件检测** - 心跳检查新邮件
2. **内容解析** - 提取正文和链接
3. **深度研究** - 抓取链接获取完整内容
4. **脚本生成** - 转换为自然播客脚本
5. **TTS生成** - 分段生成音频
6. **合并输出** - ffmpeg 合并为完整播客
7. **自动发送** - 推送到通讯工具

## 依赖

```bash
pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client requests
```

## 文件说明

| 文件 | 用途 |
|------|------|
| `email_podcast.py` | 完整功能版本 |
| `simple_podcast.py` | 简化快速版本 |
| `SKILL.md` | OpenClaw Skill 规范 |
| `requirements.txt` | Python 依赖 |

## 风险提示

- ⚠️ 邮件内容可能含敏感信息
- ⚠️ TTS API 有成本和稳定性风险
- ⚠️ WhatsApp/Signal 自动化需官方 API
