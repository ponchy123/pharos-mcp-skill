"""
Pharos MCP Skill 基础使用示例
"""
import asyncio
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.skill import PharosMCPSkill

async def main():
    """主函数"""
    print("=" * 60)
    print("Pharos MCP Skill 基础使用示例")
    print("=" * 60)
    
    # 初始化Skill
    skill = PharosMCPSkill()
    
    # 示例地址（Pharos测试网）
    example_address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    
    # 1. 查询账户余额
    print("\n1. 查询账户余额")
    print("-" * 40)
    balance = await skill.get_balance(example_address)
    print(f"地址: {balance['address']}")
    print(f"余额: {balance['balance']} {balance['token']}")
    print(f"价值: ${balance['usd_value']}")
    
    # 2. 查询交易历史
    print("\n2. 查询交易历史")
    print("-" * 40)
    transactions = await skill.get_transactions(example_address, limit=5)
    print(f"找到 {transactions['total']} 笔交易")
    for i, tx in enumerate(transactions['transactions'][:3]):
        print(f"  {i+1}. {tx['hash'][:20]}... - {tx['value']} PROS")
    
    # 3. 获取DeFi价格
    print("\n3. 获取DeFi价格")
    print("-" * 40)
    prices = await skill.get_defi_prices(["PROS", "USDC", "ETH"])
    for token, info in prices['prices'].items():
        print(f"  {token}: ${info['price']} ({info['change_24h']:+.2f}%)")
    
    # 4. AI交易分析
    print("\n4. AI交易分析")
    print("-" * 40)
    analysis = await skill.analyze_transactions(example_address, period_days=30)
    print(f"风险等级: {analysis['risk_level']}")
    print(f"检测到的模式: {', '.join(analysis['patterns'])}")
    print("建议:")
    for rec in analysis['recommendations']:
        print(f"  - {rec}")
    
    # 5. 构建交易
    print("\n5. 构建交易")
    print("-" * 40)
    to_address = "0x1234567890abcdef1234567890abcdef12345678"
    tx_result = await skill.build_transaction(to_address, "10.0")
    print(f"接收方: {tx_result['transaction']['to']}")
    print(f"金额: {tx_result['transaction']['value']} PROS")
    print(f"Gas估算: {tx_result['transaction']['gas_estimate']}")
    print(f"需要签名: {tx_result['signing_required']}")
    
    # 6. 监听事件
    print("\n6. 监听链上事件")
    print("-" * 40)
    events = await skill.watch_events("Transfer", example_address)
    print(f"事件类型: {events['event_type']}")
    print(f"监听状态: {'监听中' if events['watching'] else '已停止'}")
    
    print("\n" + "=" * 60)
    print("示例完成!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())