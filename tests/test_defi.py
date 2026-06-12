"""
DeFi模块测试
"""
import pytest
import asyncio
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.defi import PharosDeFi

@pytest.fixture
def defi():
    """创建DeFi实例"""
    return PharosDeFi()

@pytest.mark.asyncio
async def test_get_prices(defi):
    """测试获取价格"""
    tokens = ["PROS", "USDC", "ETH"]
    result = await defi.get_prices(tokens)
    
    assert "prices" in result
    assert "timestamp" in result
    assert len(result["prices"]) == len(tokens)
    
    for token in tokens:
        assert token in result["prices"]
        assert "price" in result["prices"][token]
        assert "change_24h" in result["prices"][token]

@pytest.mark.asyncio
async def test_get_pool_info(defi):
    """测试获取流动性池信息"""
    pool_name = "PROS-USDC"
    result = await defi.get_pool_info(pool_name)
    
    assert "address" in result
    assert "token0" in result
    assert "token1" in result
    assert "apy" in result
    assert "tvl" in result
    assert result["token0"] == "PROS"
    assert result["token1"] == "USDC"

@pytest.mark.asyncio
async def test_get_pool_info_not_found(defi):
    """测试获取不存在的流动性池"""
    pool_name = "NOT-EXIST"
    result = await defi.get_pool_info(pool_name)
    
    assert "error" in result
    assert "not found" in result["error"]

@pytest.mark.asyncio
async def test_get_all_pools(defi):
    """测试获取所有流动性池"""
    result = await defi.get_all_pools()
    
    assert isinstance(result, list)
    assert len(result) > 0
    
    for pool in result:
        assert "name" in pool
        assert "address" in pool
        assert "apy" in pool
        assert "tvl" in pool

@pytest.mark.asyncio
async def test_calculate_apy(defi):
    """测试计算APY"""
    pool_name = "PROS-USDC"
    result = await defi.calculate_apy(pool_name)
    
    assert "pool" in result
    assert "apy" in result
    assert "apr" in result
    assert "compounded_apy" in result
    assert result["pool"] == pool_name

@pytest.mark.asyncio
async def test_get_protocols(defi):
    """测试获取协议列表"""
    result = await defi.get_protocols()
    
    assert isinstance(result, list)
    assert len(result) > 0
    
    for protocol in result:
        assert "name" in protocol
        assert "type" in protocol
        assert "tvl" in protocol
        assert "apy" in protocol

@pytest.mark.asyncio
async def test_get_protocol_info(defi):
    """测试获取协议信息"""
    protocol_name = "PharosSwap"
    result = await defi.get_protocol_info(protocol_name)
    
    assert "name" in result
    assert "type" in result
    assert "tvl" in result
    assert result["name"] == protocol_name

@pytest.mark.asyncio
async def test_analyze_yield_opportunities(defi):
    """测试分析收益机会"""
    result = await defi.analyze_yield_opportunities()
    
    assert isinstance(result, list)
    assert len(result) > 0
    
    for opp in result:
        assert "pool" in opp
        assert "apy" in opp
        assert "tvl" in opp
        assert "risk_level" in opp

@pytest.mark.asyncio
async def test_get_defi_stats(defi):
    """测试获取DeFi统计"""
    result = await defi.get_defi_stats()
    
    assert "total_tvl" in result
    assert "average_apy" in result
    assert "total_pools" in result
    assert "total_protocols" in result
    assert result["total_pools"] > 0
    assert result["total_protocols"] > 0

if __name__ == "__main__":
    pytest.main([__file__, "-v"])