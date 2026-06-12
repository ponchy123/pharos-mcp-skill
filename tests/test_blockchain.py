"""
区块链模块测试
"""
import pytest
import asyncio
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.blockchain import PharosBlockchain

@pytest.fixture
def blockchain():
    """创建区块链实例"""
    return PharosBlockchain()

@pytest.mark.asyncio
async def test_get_balance(blockchain):
    """测试获取余额"""
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    result = await blockchain.get_balance(address)
    
    assert "address" in result
    assert "balance" in result
    assert "token" in result
    assert result["address"] == address
    assert float(result["balance"]) >= 0

@pytest.mark.asyncio
async def test_get_balance_with_token(blockchain):
    """测试获取代币余额"""
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    token = "0x1234567890abcdef1234567890abcdef12345678"
    result = await blockchain.get_balance(address, token)
    
    assert "address" in result
    assert "balance" in result
    assert result["token"] == token

@pytest.mark.asyncio
async def test_get_transactions(blockchain):
    """测试获取交易历史"""
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    result = await blockchain.get_transactions(address, limit=5)
    
    assert "transactions" in result
    assert "total" in result
    assert "address" in result
    assert result["address"] == address
    assert isinstance(result["transactions"], list)

@pytest.mark.asyncio
async def test_build_transaction(blockchain):
    """测试构建交易"""
    to_address = "0x1234567890abcdef1234567890abcdef12345678"
    value = "10.0"
    result = await blockchain.build_transaction(to_address, value)
    
    assert "transaction" in result
    assert "signing_required" in result
    assert result["transaction"]["to"] == to_address
    assert result["transaction"]["value"] == value

@pytest.mark.asyncio
async def test_mock_balance():
    """测试模拟余额"""
    blockchain = PharosBlockchain()
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    result = blockchain._mock_balance(address)
    
    assert "address" in result
    assert "balance" in result
    assert "mock" in result
    assert result["mock"] == True

@pytest.mark.asyncio
async def test_mock_transactions():
    """测试模拟交易"""
    blockchain = PharosBlockchain()
    address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
    result = blockchain._mock_transactions(address, 5)
    
    assert "transactions" in result
    assert "total" in result
    assert "mock" in result
    assert result["mock"] == True
    assert len(result["transactions"]) <= 5

def test_get_erc20_abi():
    """测试获取ERC20 ABI"""
    blockchain = PharosBlockchain()
    abi = blockchain._get_erc20_abi()
    
    assert isinstance(abi, list)
    assert len(abi) > 0
    
    # 检查是否包含标准函数
    function_names = [f["name"] for f in abi if f["type"] == "function"]
    assert "balanceOf" in function_names
    assert "decimals" in function_names

if __name__ == "__main__":
    pytest.main([__file__, "-v"])