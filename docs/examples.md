# 使用示例

## 目录

- [快速开始](#快速开始)
- [基础使用](#基础使用)
- [高级功能](#高级功能)
- [集成示例](#集成示例)

---

## 快速开始

### 安装

```bash
pip install pharos-mcp-skill
```

### 配置

```bash
export PHAROS_RPC_URL=https://rpc.pharosnetwork.xyz
```

### 第一个示例

```python
import asyncio
from src.skill import PharosMCPSkill

async def main():
    # 创建Skill实例
    skill = PharosMCPSkill()
    
    # 查询余额
    balance = await skill.get_balance("0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a")
    print(f"余额: {balance['balance']} {balance['token']}")

asyncio.run(main())
```

---

## 基础使用

### 1. 查询账户余额

```python
import asyncio
from src.skill import PharosMCPSkill

async def get_balance():
    skill = PharosMCPSkill()
    
    # 查询原生代币余额
    balance = await skill.get_balance("0x...")
    print(f"PROS余额: {balance['balance']}")
    print(f"USD价值: ${balance['usd_value']}")
    
    # 查询ERC20代币余额
    token_balance = await skill.get_balance(
        "0x...", 
        token="0x1234567890abcdef1234567890abcdef12345678"
    )
    print(f"代币余额: {token_balance['balance']}")

asyncio.run(get_balance())
```

### 2. 查询交易历史

```python
import asyncio
from src.skill import PharosMCPSkill

async def get_transactions():
    skill = PharosMCPSkill()
    
    # 获取最近10笔交易
    result = await skill.get_transactions("0x...", limit=10)
    
    print(f"共找到 {result['total']} 笔交易")
    for tx in result['transactions']:
        print(f"  {tx['hash'][:20]}... - {tx['value']} PROS")

asyncio.run(get_transactions())
```

### 3. 获取DeFi价格

```python
import asyncio
from src.skill import PharosMCPSkill

async def get_prices():
    skill = PharosMCPSkill()
    
    # 获取多个代币价格
    prices = await skill.get_defi_prices(["PROS", "USDC", "ETH"])
    
    for token, info in prices['prices'].items():
        print(f"{token}: ${info['price']} ({info['change_24h']:+.2f}%)")

asyncio.run(get_prices())
```

### 4. 分析交易模式

```python
import asyncio
from src.skill import PharosMCPSkill

async def analyze_transactions():
    skill = PharosMCPSkill()
    
    # 分析最近30天的交易
    analysis = await skill.analyze_transactions(
        "0x...", 
        period_days=30
    )
    
    print(f"风险等级: {analysis['risk_level']}")
    print(f"检测到的模式: {', '.join(analysis['patterns'])}")
    print("建议:")
    for rec in analysis['recommendations']:
        print(f"  - {rec}")

asyncio.run(analyze_transactions())
```

---

## 高级功能

### 1. 构建交易

```python
import asyncio
from src.skill import PharosMCPSkill

async def build_transaction():
    skill = PharosMCPSkill()
    
    # 构建转账交易
    tx = await skill.build_transaction(
        to="0x1234567890abcdef1234567890abcdef12345678",
        value="10.0"
    )
    
    print(f"接收方: {tx['transaction']['to']}")
    print(f"金额: {tx['transaction']['value']} PROS")
    print(f"Gas估算: {tx['transaction']['gas_estimate']}")
    
    if tx['signing_required']:
        print("交易需要签名")

asyncio.run(build_transaction())
```

### 2. 监听链上事件

```python
import asyncio
from src.skill import PharosMCPSkill

async def watch_events():
    skill = PharosMCPSkill()
    
    # 监听Transfer事件
    events = await skill.watch_events(
        event_type="Transfer",
        address="0x..."
    )
    
    print(f"事件类型: {events['event_type']}")
    print(f"监听状态: {'监听中' if events['watching'] else '已停止'}")

asyncio.run(watch_events())
```

### 3. 获取所有工具

```python
import asyncio
from src.skill import PharosMCPSkill

async def list_tools():
    skill = PharosMCPSkill()
    
    # 获取所有可用工具
    tools = skill.get_tools()
    
    print("可用工具:")
    for tool in tools:
        print(f"  - {tool.name}: {tool.description}")

asyncio.run(list_tools())
```

---

## 集成示例

### 1. 与Claude集成

```python
# MCP Server配置
{
  "mcpServers": {
    "pharos": {
      "command": "python",
      "args": ["-m", "src.skill"],
      "env": {
        "PHAROS_RPC_URL": "https://rpc.pharosnetwork.xyz"
      }
    }
  }
}
```

### 2. 与ChatGPT集成

```python
# OpenAI Function Calling
functions = [
    {
        "name": "pharos_get_balance",
        "description": "查询Pharos账户余额",
        "parameters": {
            "type": "object",
            "properties": {
                "address": {
                    "type": "string",
                    "description": "账户地址"
                }
            },
            "required": ["address"]
        }
    }
]
```

### 3. 完整AI Agent示例

```python
import asyncio
from src.skill import PharosMCPSkill

class PharosAgent:
    def __init__(self):
        self.skill = PharosMCPSkill()
    
    async def handle_query(self, query: str) -> str:
        """处理用户查询"""
        if "余额" in query or "balance" in query:
            # 提取地址
            address = self._extract_address(query)
            if address:
                balance = await self.skill.get_balance(address)
                return f"账户 {address[:10]}... 的余额为 {balance['balance']} PROS"
        
        elif "交易" in query or "transaction" in query:
            address = self._extract_address(query)
            if address:
                txs = await self.skill.get_transactions(address, limit=5)
                return f"找到 {txs['total']} 笔交易"
        
        elif "价格" in query or "price" in query:
            prices = await self.skill.get_defi_prices(["PROS", "USDC"])
            return f"PROS: ${prices['prices']['PROS']['price']}"
        
        return "抱歉，我无法理解您的查询"
    
    def _extract_address(self, text: str) -> str:
        """从文本中提取地址"""
        import re
        match = re.search(r'0x[0-9a-fA-F]{40}', text)
        return match.group(0) if match else None

async def main():
    agent = PharosAgent()
    
    # 处理查询
    queries = [
        "查询余额 0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a",
        "查看交易 0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a",
        "PROS价格是多少"
    ]
    
    for query in queries:
        response = await agent.handle_query(query)
        print(f"查询: {query}")
        print(f"回答: {response}")
        print()

asyncio.run(main())
```

### 4. 监控系统示例

```python
import asyncio
from datetime import datetime
from src.skill import PharosMCPSkill

class MonitoringSystem:
    def __init__(self, addresses: list):
        self.addresses = addresses
        self.skill = PharosMCPSkill()
        self.running = False
    
    async def start(self, interval: int = 60):
        """启动监控"""
        self.running = True
        print(f"开始监控 {len(self.addresses)} 个地址")
        
        while self.running:
            await self.check_all_addresses()
            await asyncio.sleep(interval)
    
    async def check_all_addresses(self):
        """检查所有地址"""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n[{now}] 检查地址...")
        
        for address in self.addresses:
            try:
                await self.check_address(address)
            except Exception as e:
                print(f"检查地址 {address[:10]}... 失败: {e}")
    
    async def check_address(self, address: str):
        """检查单个地址"""
        # 获取余额
        balance = await self.skill.get_balance(address)
        print(f"  {address[:10]}...: {balance['balance']} PROS")
        
        # 获取最近交易
        txs = await self.skill.get_transactions(address, limit=1)
        if txs['transactions']:
            latest_tx = txs['transactions'][0]
            print(f"    最新交易: {latest_tx['hash'][:20]}...")
    
    def stop(self):
        """停止监控"""
        self.running = False
        print("监控已停止")

async def main():
    # 创建监控系统
    addresses = [
        "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a",
        "0x1234567890abcdef1234567890abcdef12345678"
    ]
    
    monitor = MonitoringSystem(addresses)
    
    # 启动监控（每60秒检查一次）
    try:
        await monitor.start(interval=60)
    except KeyboardInterrupt:
        monitor.stop()

asyncio.run(main())
```

---

## 最佳实践

### 1. 错误处理

```python
import asyncio
from src.skill import PharosMCPSkill

async def safe_get_balance(address: str):
    skill = PharosMCPSkill()
    
    try:
        balance = await skill.get_balance(address)
        if 'error' in balance:
            print(f"查询失败: {balance['error']}")
            return None
        return balance
    except Exception as e:
        print(f"异常: {e}")
        return None
```

### 2. 缓存结果

```python
import asyncio
from datetime import datetime, timedelta
from src.skill import PharosMCPSkill

class CachedSkill:
    def __init__(self):
        self.skill = PharosMCPSkill()
        self.cache = {}
        self.cache_duration = timedelta(minutes=5)
    
    async def get_cached_balance(self, address: str):
        """获取缓存的余额"""
        now = datetime.now()
        
        # 检查缓存
        if address in self.cache:
            cached_time, cached_data = self.cache[address]
            if now - cached_time < self.cache_duration:
                return cached_data
        
        # 获取新数据
        balance = await self.skill.get_balance(address)
        self.cache[address] = (now, balance)
        
        return balance
```

### 3. 批量查询

```python
import asyncio
from src.skill import PharosMCPSkill

async def batch_get_balances(addresses: list):
    """批量查询余额"""
    skill = PharosMCPSkill()
    
    # 并发查询
    tasks = [skill.get_balance(addr) for addr in addresses]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    
    # 处理结果
    balances = {}
    for addr, result in zip(addresses, results):
        if isinstance(result, Exception):
            print(f"查询 {addr[:10]}... 失败: {result}")
            balances[addr] = None
        else:
            balances[addr] = result
    
    return balances
```

---

## 常见问题

### Q: 如何处理网络连接错误？

A: 建议实现重试机制：

```python
import asyncio

async def retry_async(func, max_retries=3, delay=1):
    for attempt in range(max_retries):
        try:
            return await func()
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            await asyncio.sleep(delay * (attempt + 1))
```

### Q: 如何处理大量交易历史？

A: 建议使用分页查询：

```python
async def get_all_transactions(address: str, page_size: int = 100):
    """获取所有交易（分页）"""
    all_transactions = []
    offset = 0
    
    while True:
        result = await skill.get_transactions(address, limit=page_size, offset=offset)
        transactions = result['transactions']
        
        if not transactions:
            break
        
        all_transactions.extend(transactions)
        offset += page_size
    
    return all_transactions
```

### Q: 如何与Web框架集成？

A: 示例（FastAPI）：

```python
from fastapi import FastAPI
from src.skill import PharosMCPSkill

app = FastAPI()
skill = PharosMCPSkill()

@app.get("/balance/{address}")
async def get_balance(address: str):
    return await skill.get_balance(address)

@app.get("/transactions/{address}")
async def get_transactions(address: str, limit: int = 10):
    return await skill.get_transactions(address, limit)
```