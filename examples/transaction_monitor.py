"""
Pharos MCP Skill 交易监控示例
"""
import asyncio
import sys
import os
from datetime import datetime, timedelta

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.skill import PharosMCPSkill

class TransactionMonitor:
    """交易监控器"""
    
    def __init__(self, address: str):
        self.address = address
        self.skill = PharosMCPSkill()
        self.running = False
        self.last_check = None
        
    async def start(self, interval_seconds: int = 60):
        """启动监控"""
        self.running = True
        print(f"开始监控地址: {self.address}")
        print(f"检查间隔: {interval_seconds}秒")
        print("按 Ctrl+C 停止监控")
        
        while self.running:
            try:
                await self.check_transactions()
                await asyncio.sleep(interval_seconds)
            except KeyboardInterrupt:
                self.stop()
            except Exception as e:
                print(f"监控错误: {e}")
                await asyncio.sleep(10)
    
    def stop(self):
        """停止监控"""
        self.running = False
        print("监控已停止")
    
    async def check_transactions(self):
        """检查交易"""
        now = datetime.now()
        print(f"\n[{now.strftime('%Y-%m-%d %H:%M:%S')}] 检查交易...")
        
        # 获取最新交易
        result = await self.skill.get_transactions(self.address, limit=10)
        
        if result.get('error'):
            print(f"获取交易失败: {result['error']}")
            return
        
        transactions = result['transactions']
        print(f"找到 {len(transactions)} 笔交易")
        
        # 分析交易
        if transactions:
            await self.analyze_transactions(transactions)
        
        self.last_check = now
    
    async def analyze_transactions(self, transactions: list):
        """分析交易"""
        print("\n交易分析:")
        print("-" * 40)
        
        total_value = 0
        for tx in transactions:
            value = float(tx.get('value', 0))
            total_value += value
            print(f"  {tx['hash'][:20]}...")
            print(f"    金额: {tx['value']} PROS")
            print(f"    时间: {datetime.fromtimestamp(tx['timestamp']).strftime('%Y-%m-%d %H:%M:%S')}")
        
        print(f"\n总交易价值: {total_value:.2f} PROS")
        
        # AI分析
        analysis = await self.skill.analyze_transactions(self.address)
        print(f"风险等级: {analysis['risk_level']}")
        print(f"检测到的模式: {', '.join(analysis['patterns'])}")

async def main():
    """主函数"""
    print("=" * 60)
    print("Pharos MCP Skill 交易监控示例")
    print("=" * 60)
    
    # 监控地址
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    
    # 创建监控器
    monitor = TransactionMonitor(address)
    
    # 启动监控（每60秒检查一次）
    try:
        await monitor.start(interval_seconds=60)
    except KeyboardInterrupt:
        monitor.stop()

if __name__ == "__main__":
    asyncio.run(main())