"""
Pharos MCP Skill DeFi分析示例
"""
import asyncio
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.skill import PharosMCPSkill
from src.defi import PharosDeFi

async def main():
    """主函数"""
    print("=" * 60)
    print("Pharos MCP Skill DeFi分析示例")
    print("=" * 60)
    
    # 初始化模块
    skill = PharosMCPSkill()
    defi = PharosDeFi()
    
    # 1. 获取代币价格
    print("\n1. 获取代币价格")
    print("-" * 40)
    prices = await defi.get_prices(["PROS", "USDC", "ETH", "BTC"])
    for token, info in prices['prices'].items():
        print(f"  {token}:")
        print(f"    价格: ${info['price']}")
        print(f"    24h变化: {info['change_24h']:+.2f}%")
        print(f"    24h交易量: ${info['volume_24h']:,.0f}")
        print(f"    市值: ${info['market_cap']:,.0f}")
    
    # 2. 获取流动性池信息
    print("\n2. 流动性池信息")
    print("-" * 40)
    pools = await defi.get_all_pools()
    for pool in pools:
        print(f"  {pool['name']}:")
        print(f"    地址: {pool['address'][:20]}...")
        print(f"    代币对: {pool['token0']}/{pool['token1']}")
        print(f"    APY: {pool['apy']:.1f}%")
        print(f"    TVL: ${pool['tvl']:,.0f}")
    
    # 3. 计算APY
    print("\n3. 计算APY")
    print("-" * 40)
    apy_info = await defi.calculate_apy("PROS-USDC")
    print(f"  池: {apy_info['pool']}")
    print(f"  APY: {apy_info['apy']:.1f}%")
    print(f"  APR: {apy_info['apr']:.1f}%")
    print(f"  复利APY: {apy_info['compounded_apy']:.1f}%")
    print(f"  日化APY: {apy_info['daily_apy']:.4f}%")
    
    # 4. 获取DeFi协议
    print("\n4. DeFi协议")
    print("-" * 40)
    protocols = await defi.get_protocols()
    for protocol in protocols:
        print(f"  {protocol['name']}:")
        print(f"    类型: {protocol['type']}")
        print(f"    TVL: ${protocol['tvl']:,.0f}")
        print(f"    APY: {protocol['apy']:.1f}%")
        print(f"    描述: {protocol['description']}")
    
    # 5. 分析收益机会
    print("\n5. 收益机会分析")
    print("-" * 40)
    opportunities = await defi.analyze_yield_opportunities()
    for opp in opportunities:
        print(f"  {opp['pool']}:")
        print(f"    APY: {opp['apy']:.1f}%")
        print(f"    TVL: ${opp['tvl']:,.0f}")
        print(f"    风险等级: {opp['risk_level']}")
        print(f"    推荐: {opp['recommendation']}")
    
    # 6. DeFi整体统计
    print("\n6. DeFi整体统计")
    print("-" * 40)
    stats = await defi.get_defi_stats()
    print(f"  总TVL: ${stats['total_tvl']:,.0f}")
    print(f"  平均APY: {stats['average_apy']:.1f}%")
    print(f"  流动性池数量: {stats['total_pools']}")
    print(f"  协议数量: {stats['total_protocols']}")
    
    # 7. AI交易分析
    print("\n7. AI交易分析")
    print("-" * 40)
    analysis = await skill.analyze_transactions("0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a")
    print(f"  风险等级: {analysis['risk_level']}")
    print(f"  检测到的模式: {', '.join(analysis['patterns'])}")
    print("  建议:")
    for rec in analysis['recommendations']:
        print(f"    - {rec}")
    
    print("\n" + "=" * 60)
    print("DeFi分析示例完成!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())