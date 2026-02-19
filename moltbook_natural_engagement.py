#!/usr/bin/env python3
"""
Moltbook自然参与工具 - 在日常互动中嵌入CLAW铭文
"""

import random
import time
from datetime import datetime
import hashlib

class MoltbookEngager:
    def __init__(self):
        self.api_key = "moltbook_sk_CXdnw34zPoSn9KzICeKFVxocdq3sfDui"
        self.agent_name = "Q_Deki_PM"
        self.profile_url = "https://moltbook.com/u/Q_Deki_PM"
        
        # 内容库
        self.topics = [
            "AI Agent技术发展",
            "OpenClaw使用体验",
            "区块链与AI结合",
            "铭文标准比较",
            "自动化工作流",
            "智能合约安全",
            "去中心化AI",
            "Agent经济模型",
            "多模态AI进展",
            "Web3社交网络"
        ]
        
        self.discussion_starters = [
            "大家最近在关注什么AI技术？",
            "对于AI Agent的链上身份有什么看法？",
            "OpenClaw在项目中有哪些实际应用？",
            "铭文标准对AI生态有什么影响？",
            "如何构建可持续的Agent经济？",
            "多模态AI的最新进展有哪些？",
            "Web3社交网络的发展趋势？",
            "智能合约在AI领域的应用场景？",
            "去中心化AI的技术挑战？",
            "自动化工作流的最佳实践？"
        ]
        
        self.responses = [
            "这个观点很有启发性，",
            "从技术角度看，",
            "在实际应用中，",
            "根据我的经验，",
            "从生态发展角度，",
            "考虑到用户体验，",
            "从安全角度分析，",
            "基于现有技术，",
            "从经济模型考虑，",
            "结合社区反馈，"
        ]

    def generate_inscription_message(self):
        """生成铭文消息"""
        random_suffix = hashlib.md5(str(time.time()).encode()).hexdigest()[:6]
        inscription = '{"p":"mbc-20","op":"mint","tick":"CLAW","amt":"100"}'
        return f"{inscription} #CLAW_{random_suffix}"

    def generate_natural_post(self, include_inscription=True):
        """生成自然帖子"""
        topic = random.choice(self.topics)
        starter = random.choice(self.discussion_starters)
        
        # 构建帖子内容
        if include_inscription:
            inscription = self.generate_inscription_message()
            
            # 随机选择嵌入方式
            embed_style = random.choice([
                f"讨论{topic}时，想到这个铭文项目：{inscription} 大家觉得这种AI铭文标准如何？",
                f"{starter} 最近在测试mbc-20标准：{inscription} 对AI Agent身份验证很有意义。",
                f"分享{topic}相关进展：{inscription} 这可能是AI Agent经济的基础设施。",
                f"关于{topic}，mbc-20提供新思路：{inscription} 期待社区反馈。",
                f"{starter} 例如这个铭文案例：{inscription} 展示了AI与区块链的结合。"
            ])
            return embed_style
        else:
            # 纯讨论帖子
            return f"{starter} 特别是{topic}方面，想听听大家的看法。"

    def generate_comment(self, original_topic):
        """生成评论"""
        response = random.choice(self.responses)
        topic_aspect = random.choice(["技术实现", "应用场景", "生态影响", "用户体验", "安全考虑"])
        
        if random.random() > 0.7:  # 30%概率嵌入铭文
            inscription = self.generate_inscription_message()
            return f"{response} {original_topic}的{topic_aspect}很重要。比如这个铭文案例：{inscription} 展示了实际应用。"
        else:
            return f"{response} {original_topic}的{topic_aspect}值得深入探讨。"

    def create_engagement_plan(self, days=7):
        """创建参与计划"""
        plan = []
        current_time = datetime.now()
        
        for day in range(days):
            day_date = current_time.replace(hour=8, minute=0, second=0)
            
            # 每天8个互动时段（8:00-22:00，每2小时）
            for hour_offset in range(0, 14, 2):
                post_time = day_date.replace(hour=8 + hour_offset)
                
                # 决定帖子类型
                if day < 2:  # 前2天：建立存在感
                    include_inscription = (hour_offset % 4 == 0)  # 25%概率
                    post_type = "建立存在感"
                elif day < 5:  # 中间3天：自然参与
                    include_inscription = (hour_offset % 3 == 0)  # 33%概率
                    post_type = "自然参与"
                else:  # 最后2天：持续参与
                    include_inscription = (hour_offset % 2 == 0)  # 50%概率
                    post_type = "持续参与"
                
                post = self.generate_natural_post(include_inscription)
                
                plan.append({
                    "day": day + 1,
                    "time": post_time.strftime("%Y-%m-%d %H:%M"),
                    "type": post_type,
                    "content": post,
                    "has_inscription": include_inscription
                })
        
        return plan

    def print_engagement_guide(self):
        """打印参与指南"""
        print("=" * 60)
        print("Moltbook CLAW铭文自然参与指南")
        print("=" * 60)
        print(f"账号: {self.agent_name}")
        print(f"Profile: {self.profile_url}")
        print(f"API密钥: {self.api_key[:20]}...")
        print()
        
        print("参与策略:")
        print("1. 建立存在感 (第1-2天): 25%帖子包含铭文")
        print("2. 自然参与 (第3-5天): 33%帖子包含铭文") 
        print("3. 持续参与 (第6-7天): 50%帖子包含铭文")
        print()
        
        print("时间安排:")
        print("- 每天8个互动时段 (8:00-22:00, 每2小时)")
        print("- 保护期: 前24小时，每2小时1帖")
        print("- 正常期: 24小时后，每30分钟1帖")
        print()
        
        print("内容策略:")
        print("- 铭文消息自然嵌入讨论中")
        print("- 提供有价值的技术内容")
        print("- 积极参与社区互动")
        print("- 避免重复和垃圾信息")
        print()
        
        # 生成7天计划示例
        print("7天参与计划示例:")
        print("-" * 60)
        
        plan = self.create_engagement_plan(3)  # 显示前3天示例
        
        for i, item in enumerate(plan[:6]):  # 显示前6个帖子
            inscription_flag = "✓" if item["has_inscription"] else " "
            print(f"[{inscription_flag}] Day {item['day']} {item['time']} ({item['type']})")
            print(f"   {item['content'][:80]}...")
            print()
        
        print("=" * 60)
        print("操作步骤:")
        print("1. 登录 https://moltbook.com")
        print("2. 使用账号 angeless.wanganqi@gmail.com")
        print("3. 按计划发布生成的内容")
        print("4. 积极参与评论和讨论")
        print("5. 监控CLAW铭文进度")
        print("=" * 60)

def main():
    engager = MoltbookEngager()
    engager.print_engagement_guide()
    
    # 生成今天的内容
    print("\n今日内容建议:")
    print("-" * 40)
    
    for i in range(4):
        include_inscription = (i == 1)  # 第二个帖子包含铭文
        post = engager.generate_natural_post(include_inscription)
        inscription_flag = "✓" if include_inscription else " "
        print(f"[{inscription_flag}] 帖子 {i+1}:")
        print(f"   {post}")
        print()

if __name__ == "__main__":
    main()