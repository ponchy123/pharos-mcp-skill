"""
集成测试
"""
import pytest
import asyncio
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.skill import PharosMCPSkill
from src.blockchain import PharosBlockchain
from src.defi import PharosDeFi

@pytest.fixture
def skill():
    """创建Skill实例"""
    return PharosMCPSkill()

@pytest.mark.asyncio
async def test_skill_initialization(skill):
    """测试Skill初始化"""
    assert skill.rpc_url == "https://rpc.pharosnetwork.xyz"
    assert skill.blockchain is not None
    assert skill.defi is not None

@pytest.mark.asyncio
async def test_get_balance(skill):
    """测试获取余额"""
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    result = await skill.get_balance(address)
    
    assert "address" in result
    assert "balance" in result
    assert "token" in result
    # 地址可能被转换为checksum格式（小写），所以只检查是否包含地址
    assert result["address"].lower() == address.lower()

@pytest.mark.asyncio
async def test_get_transactions(skill):
    """测试获取交易"""
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    result = await skill.get_transactions(address, limit=5)
    
    assert "transactions" in result
    assert "total" in result
    assert isinstance(result["transactions"], list)

@pytest.mark.asyncio
async def test_get_defi_prices(skill):
    """测试获取DeFi价格"""
    tokens = ["PROS", "USDC"]
    result = await skill.get_defi_prices(tokens)
    
    assert "prices" in result
    assert "timestamp" in result
    assert len(result["prices"]) == len(tokens)

@pytest.mark.asyncio
async def test_analyze_transactions(skill):
    """测试分析交易"""
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    result = await skill.analyze_transactions(address, period_days=30)
    
    assert "risk_level" in result
    assert "patterns" in result
    assert "recommendations" in result
    assert isinstance(result["patterns"], list)
    assert isinstance(result["recommendations"], list)

@pytest.mark.asyncio
async def test_build_transaction(skill):
    """测试构建交易"""
    to_address = "0x1234567890abcdef1234567890abcdef12345678"
    value = "10.0"
    result = await skill.build_transaction(to_address, value)
    
    assert "transaction" in result
    assert "signing_required" in result
    assert result["transaction"]["to"] == to_address
    assert result["transaction"]["value"] == value

@pytest.mark.asyncio
async def test_watch_events(skill):
    """测试监听事件"""
    event_type = "Transfer"
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    result = await skill.watch_events(event_type, address)
    
    assert "events" in result
    assert "watching" in result
    assert "event_type" in result
    assert result["event_type"] == event_type

@pytest.mark.asyncio
async def test_get_tools(skill):
    """测试获取工具列表"""
    tools = skill.get_tools()
    
    assert isinstance(tools, list)
    assert len(tools) == 6
    
    tool_names = [t.name for t in tools]
    assert "pharos_get_balance" in tool_names
    assert "pharos_get_transactions" in tool_names
    assert "pharos_get_defi_prices" in tool_names
    assert "pharos_analyze_transactions" in tool_names
    assert "pharos_build_transaction" in tool_names
    assert "pharos_watch_events" in tool_names

@pytest.mark.asyncio
async def test_end_to_end_flow(skill):
    """测试端到端流程"""
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    
    # 1. 获取余额
    balance = await skill.get_balance(address)
    assert "balance" in balance
    
    # 2. 获取交易
    transactions = await skill.get_transactions(address, limit=3)
    assert "transactions" in transactions
    
    # 3. 获取价格
    prices = await skill.get_defi_prices(["PROS"])
    assert "prices" in prices
    
    # 4. 分析交易
    analysis = await skill.analyze_transactions(address)
    assert "risk_level" in analysis
    
    # 5. 构建交易
    tx = await skill.build_transaction("0x1234567890abcdef1234567890abcdef12345678", "1.0")
    assert "transaction" in tx

if __name__ == "__main__":
    pytest.main([__file__, "-v"])