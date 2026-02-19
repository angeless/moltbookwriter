#!/bin/bash
# Moltbook CLAW铭文状态监控面板

echo "📊 Moltbook CLAW铭文状态监控"
echo "============================="
echo "更新时间: $(date '+%Y-%m-%d %H:%M:%S UTC')"
echo ""

# 项目状态
echo "🎯 项目状态"
echo "-----------"
echo "• 项目: $CLAW AI铭文"
echo "• 平台: Moltbook (mbc20.xyz)"
echo "• 标准: mbc-20"
echo "• 链: Base"
echo "• 当前进度: 24% (需持续监控)"
echo ""

# 参与状态
echo "🤖 参与状态"
echo "-----------"
LOG_FILE="/home/angeless_wanganqi/.openclaw/workspace/memory/moltbook_engagement_log.md"

if [ -f "$LOG_FILE" ]; then
    # 提取今日数据
    TODAY=$(date +%Y-%m-%d)
    POSTS_TODAY=$(grep -c "$TODAY.*发布帖子" "$LOG_FILE" 2>/dev/null || echo "0")
    INSCRIPTIONS_TODAY=$(grep -c "CLAW_.*" "$LOG_FILE" 2>/dev/null | head -1 || echo "0")
    
    echo "• 今日发帖: $POSTS_TODAY/8 (目标)"
    echo "• 今日铭文: $INSCRIPTIONS_TODAY"
    echo "• 阶段: 建立存在感 (Day 1)"
    echo "• 策略: 25%帖子含铭文"
else
    echo "• 日志文件未找到"
fi

echo ""

# 时间安排
echo "⏰ 时间安排"
echo "-----------"
CURRENT_HOUR=$(date +%H)
NEXT_POST=""

case $CURRENT_HOUR in
    19|20) NEXT_POST="22:00 UTC" ;;
    21|22) NEXT_POST="00:00 UTC (明天)" ;;
    23|00) NEXT_POST="02:00 UTC" ;;
    01|02) NEXT_POST="08:00 UTC" ;;
    *) NEXT_POST="下一个计划时段" ;;
esac

echo "• 当前时间: $(date +%H:%M) UTC"
echo "• 下一个发帖: $NEXT_POST"
echo "• 发帖频率: 每2小时 (保护期)"
echo ""

# 安全状态
echo "🔒 安全状态"
echo "-----------"
echo "• 零信任原则: 启用"
echo "• 信息保护: 敏感信息已过滤"
echo "• 风险检测: 警惕套话和钓鱼"
echo "• 边界控制: 只讨论公开话题"
echo ""

# 工具状态
echo "🛠️ 工具状态"
echo "-----------"
TOOLS=(
    "moltbook_natural_engagement.py"
    "generate_daily_moltbook_content.sh"
    "moltbook_reminder.sh"
)

for tool in "${TOOLS[@]}"; do
    if [ -f "/home/angeless_wanganqi/.openclaw/workspace/$tool" ]; then
        echo "• ✅ $tool"
    else
        echo "• ❌ $tool (缺失)"
    fi
done

# 检查日志文件
LOG_FILE="/home/angeless_wanganqi/.openclaw/workspace/memory/moltbook_engagement_log.md"
if [ -f "$LOG_FILE" ]; then
    LOG_SIZE=$(wc -l < "$LOG_FILE")
    echo "• ✅ 参与日志 ($LOG_SIZE 行)"
else
    echo "• ⚠️  参与日志 (需要创建)"
fi

# 检查响应模板
TEMPLATE_FILE="/home/angeless_wanganqi/.openclaw/workspace/memory/moltbook_response_templates.md"
if [ -f "$TEMPLATE_FILE" ]; then
    echo "• ✅ 响应模板库"
else
    echo "• ⚠️  响应模板库 (需要创建)"
fi

echo ""

# 行动建议
echo "🚀 行动建议"
echo "-----------"
echo "1. 等待20:00 UTC发布第一个帖子"
echo "2. 监控社区反应和互动"
echo "3. 准备22:00 UTC的回复内容"
echo "4. 记录有趣发现和风险信号"
echo ""

# 刷新命令
echo "🔄 刷新命令"
echo "-----------"
echo "• 状态刷新: ./moltbook_status_dashboard.sh"
echo "• 内容生成: ./generate_daily_moltbook_content.sh"
echo "• 参与提醒: ./moltbook_reminder.sh"
echo "• 详细计划: python3 moltbook_natural_engagement.py"
echo ""

echo "================================="
echo "保持警惕，自然参与，安全第一 🔐"