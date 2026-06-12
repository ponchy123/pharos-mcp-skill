# API参考文档

## 目录

- [MCP工具](#mcp工具)
- [Skill类](#skill类)
- [Blockchain类](#blockchain类)
- [DeFi类](#defi类)
- [AI分析器](#ai分析器)

---

## MCP工具

### pharos_get_balance

查询Pharos网络上指定地址的代币余额。

**参数:**

| 参数 | 类型 | 必需 | 描述 |
|------|------|------|------|
| address | string | 是 | 要查询的账户地址 |
| token | string | 否 | 代币合约地址，默认为PROS |

**返回值:**

```json
{
  "address": "0x...",
  "balance": "1000.00",
  "token": "PROS",
  "usd_value": "5000.00",
  "block_number": 1000000
}
```

**示例:**

```python
from src.skill import PharosMCPSkill

skill = PharosMCPSkill()
balance = await skill.get_balance("0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a")
print(balance['balance'])
```

---

### pharos_get_transactions

查询指定地址的交易历史记录。

**参数:**

| 参数 | 类型 | 必需 | 描述 |
|------|------|------|------|
| address | string | 是 | 要查询的账户地址 |
| limit | integer | 否 | 返回的交易数量，默认为10 |

**返回值:**

```json
{
  "transactions": [
    {
      "hash": "0x...",
      "from": "0x...",
      "to": "0x...",
      "value": "100.00",
      "gas": 21000,
      "gas_price": "20",
      "nonce": 0,
      "block_number": 1000000,
      "timestamp": 1686566400
    }
  ],
  "total": 1,
  "address": "0x..."
}
```

**示例:**

```python
transactions = await skill.get_transactions("0x...", limit=5)
for tx in transactions['transactions']:
    print(f"交易哈希: {tx['hash']}")
```

---

### pharos_get_defi_prices

获取Pharos DeFi生态中的代币价格。

**参数:**

| 参数 | 类型 | 必需 | 描述 |
|------|------|------|------|
| tokens | array | 是 | 要查询价格的代币列表 |

**返回值:**

```json
{
  "prices": {
    "PROS": {
      "price": 5.0,
      "change_24h": 2.5,
      "volume_24h": 1000000,
      "market_cap": 100000000
    }
  },
  "timestamp": "2026-06-12T10:00:00Z"
}
```

**示例:**

```python
prices = await skill.get_defi_prices(["PROS", "USDC"])
print(prices['prices']['PROS']['price'])
```

---

### pharos_analyze_transactions

分析交易历史，识别模式和风险。

**参数:**

| 参数 | 类型 | 必需 | 描述 |
|------|------|------|------|
| address | string | 是 | 要分析的账户地址 |
| period_days | integer | 否 | 分析的时间范围(天)，默认为30 |

**返回值:**

```json
{
  "risk_level": "low",
  "patterns": ["regular_defi_user", "moderate_frequency"],
  "recommendations": [
    "Consider staking PROS for better yields",
    "Your transaction patterns look healthy"
  ],
  "analysis_timestamp": "2026-06-12T10:00:00Z"
}
```

**示例:**

```python
analysis = await skill.analyze_transactions("0x...", period_days=30)
print(f"风险等级: {analysis['risk_level']}")
```

---

### pharos_build_transaction

构建Pharos网络交易。

**参数:**

| 参数 | 类型 | 必需 | 描述 |
|------|------|------|------|
| to | string | 是 | 接收方地址 |
| value | string | 是 | 转账金额 |
| token | string | 否 | 代币合约地址(可选) |

**返回值:**

```json
{
  "transaction": {
    "to": "0x...",
    "value": "10.0",
    "gas_estimate": "21000",
    "nonce": 123
  },
  "signing_required": true
}
```

**示例:**

```python
tx = await skill.build_transaction("0x...", "10.0")
if tx['signing_required']:
    print("需要签名交易")
```

---

### pharos_watch_events

监听Pharos网络上的特定事件。

**参数:**

| 参数 | 类型 | 必需 | 描述 |
|------|------|------|------|
| event_type | string | 是 | 要监听的事件类型 |
| address | string | 否 | 相关地址(可选) |

**返回值:**

```json
{
  "events": [],
  "watching": true,
  "event_type": "Transfer"
}
```

**示例:**

```python
events = await skill.watch_events("Transfer", "0x...")
print(f"监听状态: {events['watching']}")
```

---

## Skill类

### PharosMCPSkill

Pharos MCP Skill主类。

**初始化:**

```python
skill = PharosMCPSkill(rpc_url="https://rpc.pharosnetwork.xyz")
```

**方法:**

| 方法 | 描述 |
|------|------|
| get_balance(address, token=None) | 查询账户余额 |
| get_transactions(address, limit=10) | 查询交易历史 |
| get_defi_prices(tokens) | 获取DeFi价格 |
| analyze_transactions(address, period_days=30) | 分析交易模式 |
| build_transaction(to, value, token=None) | 构建交易 |
| watch_events(event_type, address=None) | 监听链上事件 |
| get_tools() | 获取所有可用工具 |

---

## Blockchain类

### PharosBlockchain

Pharos区块链交互类。

**初始化:**

```python
blockchain = PharosBlockchain(rpc_url="https://rpc.pharosnetwork.xyz")
```

**方法:**

| 方法 | 描述 |
|------|------|
| get_balance(address, token=None) | 查询账户余额 |
| get_transactions(address, limit=10) | 查询交易历史 |
| build_transaction(to, value, token=None) | 构建交易 |
| send_raw_transaction(signed_tx) | 发送签名交易 |
| get_block_number() | 获取当前区块号 |
| get_block(block_number=None) | 获取区块信息 |
| get_transaction(tx_hash) | 获取交易详情 |
| get_receipt(tx_hash) | 获取交易收据 |
| estimate_gas(transaction) | 估算Gas费用 |

---

## DeFi类

### PharosDeFi

Pharos DeFi交互类。

**初始化:**

```python
defi = PharosDeFi(blockchain=blockchain_instance)
```

**方法:**

| 方法 | 描述 |
|------|------|
| get_prices(tokens) | 获取代币价格 |
| get_pool_info(pool_name) | 获取流动性池信息 |
| get_all_pools() | 获取所有流动性池 |
| calculate_apy(pool_name) | 计算年化收益率 |
| get_protocols() | 获取DeFi协议列表 |
| get_protocol_info(protocol_name) | 获取协议详细信息 |
| analyze_yield_opportunities() | 分析收益机会 |
| get_defi_stats() | 获取DeFi整体统计 |

---

## AI分析器

### AIAnalyzer

AI智能分析器。

**初始化:**

```python
analyzer = AIAnalyzer()
```

**方法:**

| 方法 | 描述 |
|------|------|
| analyze_transactions(transactions) | 分析交易历史 |
| get_ai_insights(address, transactions) | 获取AI洞察 |

---

## 错误处理

所有API在出错时会返回包含`error`字段的响应：

```json
{
  "error": "错误描述"
}
```

**常见错误:**

| 错误 | 描述 | 解决方案 |
|------|------|----------|
| Address not found | 地址不存在 | 检查地址格式 |
| Network error | 网络连接错误 | 检查网络连接 |
| Invalid token | 代币无效 | 验证代币合约地址 |
| Insufficient funds | 余额不足 | 确保账户有足够的余额 |

---

## 示例代码

### 完整示例

```python
import asyncio
from src.skill import PharosMCPSkill

async def main():
    # 初始化Skill
    skill = PharosMCPSkill()
    
    # 查询余额
    balance = await skill.get_balance("0x...")
    print(f"余额: {balance['balance']} {balance['token']}")
    
    # 查询交易
    txs = await skill.get_transactions("0x...", limit=5)
    for tx in txs['transactions']:
        print(f"交易: {tx['hash'][:20]}...")
    
    # 获取价格
    prices = await skill.get_defi_prices(["PROS", "USDC"])
    for token, info in prices['prices'].items():
        print(f"{token}: ${info['price']}")
    
    # 分析交易
    analysis = await skill.analyze_transactions("0x...")
    print(f"风险等级: {analysis['risk_level']}")

if __name__ == "__main__":
    asyncio.run(main())
```