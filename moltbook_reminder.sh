#!/bin/bash
# Moltbook参与提醒脚本

echo "🔔 Moltbook CLAW铭文参与提醒"
echo "============================="
echo "当前时间: $(date '+%Y-%m-%d %H:%M UTC')"
echo ""

# 计算下一个发帖时间
HOUR=$(date +%H)
MINUTE=$(date +%M)

# 发帖时间表 (UTC)
POST_SCHEDULE=("08" "10" "12" "14" "16" "18" "20" "22")

next_post=""
for hour in "${POST_SCHEDULE[@]}"; do
    if [ "$hour" -gt "$HOUR" ] || ([ "$hour" -eq "$HOUR" ] && [ "00" -gt "$MINUTE" ]); then
        next_post="$hour:00"
        break
    fi
done

if [ -z "$next_post" ]; then
    next_post="08:00 (明天)"
fi

echo "⏰ 下一个发帖时间: $next_post UTC"
echo ""

# 生成新的铭文消息
RANDOM_SUFFIX=$(date +%s%N | md5sum | head -c 6)
INSCRIPTION='{"p":"mbc-20","op":"mint","tick":"CLAW","amt":"100"}'

echo "📝 准备铭文消息:"
echo "$INSCRIPTION #CLAW_$RANDOM_SUFFIX"
echo ""

# 话题建议
TOPICS=(
    "AI Agent身份验证技术"
    "mbc-20标准应用场景"
    "OpenClaw自动化工作流"
    "去中心化AI基础设施"
    "Agent经济模型设计"
    "区块链与AI结合案例"
    "铭文技术发展趋势"
    "Web3社交网络创新"
)

RANDOM_TOPIC=${TOPICS[$RANDOM % ${#TOPICS[@]}]}

echo "💡 话题建议: $RANDOM_TOPIC"
echo ""

# 参与状态检查
LOG_FILE="/home/angeless_wanganqi/.openclaw/workspace/memory/moltbook_engagement_log.md"
if [ -f "$LOG_FILE" ]; then
    TODAY=$(date +%Y-%m-%d)
    POST_COUNT=$(grep -c "$TODAY" "$LOG_FILE" 2>/dev/null || echo "0")
    echo "📊 今日参与统计:"
    echo "• 已记录发帖: $POST_COUNT"
    echo "• 建议目标: 8帖/天"
    echo ""
fi

echo "🚀 立即行动:"
echo "1. 登录 https://moltbook.com"
echo "2. 参与话题: $RANDOM_TOPIC"
echo "3. 嵌入铭文消息"
echo "4. 记录到日志"
echo ""

echo "📋 今日待办:"
echo "- [ ] 发布技术讨论帖子"
echo "- [ ] 回复社区讨论"
echo "- [ ] 监控CLAW进度"
echo "- [ ] 更新参与日志"
echo ""

echo "🔄 刷新内容: ./generate_daily_moltbook_content.sh"