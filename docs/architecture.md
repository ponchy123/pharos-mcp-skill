# 架构设计文档

## 目录

- [系统架构](#系统架构)
- [模块设计](#模块设计)
- [数据流](#数据流)
- [技术选型](#技术选型)

---

## 系统架构

### 整体架构

```
┌─────────────────────────────────────────────────────────────┐
│                    AI Application Layer                     │
│         (Claude / ChatGPT / Custom AI Agents)              │
├─────────────────────────────────────────────────────────────┤
│                    MCP Protocol Layer                       │
│              (Model Context Protocol)                       │
├─────────────────────────────────────────────────────────────┤
│                    Pharos MCP Skill                         │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │  Blockchain  │ │    DeFi     │ │     AI      │          │
│  │    Skill     │ │   Skill     │ │  Analyzer   │          │
│  └─────────────┘ └─────────────┘ └─────────────┘          │
├─────────────────────────────────────────────────────────────┤
│                    External Services                        │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │   Pharos    │ │   Price     │ │   Oracle    │          │
│  │   Network   │ │   Feed      │ │   Service   │          │
│  └─────────────┘ └─────────────┘ └─────────────┘          │
└─────────────────────────────────────────────────────────────┘
```

### 分层设计

1. **AI Application Layer**: 与用户交互的AI应用
2. **MCP Protocol Layer**: 标准化的工具调用协议
3. **Pharos MCP Skill**: 核心业务逻辑
4. **External Services**: 外部服务集成

---

## 模块设计

### 1. Skill模块 (skill.py)

**职责:**
- MCP协议实现
- 工具注册和分发
- 请求路由和响应格式化

**接口:**

```python
class PharosMCPSkill:
    async def get_balance(address: str, token: str = None) -> Dict
    async def get_transactions(address: str, limit: int = 10) -> Dict
    async def get_defi_prices(tokens: List[str]) -> Dict
    async def analyze_transactions(address: str, period_days: int = 30) -> Dict
    async def build_transaction(to: str, value: str, token: str = None) -> Dict
    async def watch_events(event_type: str, address: str = None) -> Dict
    def get_tools() -> List[Tool]
```

### 2. Blockchain模块 (blockchain.py)

**职责:**
- Pharos网络交互
- 交易构建和发送
- 链上数据查询

**接口:**

```python
class PharosBlockchain:
    async def get_balance(address: str, token: str = None) -> Dict
    async def get_transactions(address: str, limit: int = 10) -> Dict
    async def build_transaction(to: str, value: str, token: str = None) -> Dict
    async def send_raw_transaction(signed_tx: str) -> Dict
    async def get_block_number() -> int
    async def get_block(block_number: int = None) -> Dict
    async def get_transaction(tx_hash: str) -> Dict
    async def get_receipt(tx_hash: str) -> Dict
    async def estimate_gas(transaction: Dict) -> int
```

### 3. DeFi模块 (defi.py)

**职责:**
- DeFi协议交互
- 价格数据获取
- 流动性池管理

**接口:**

```python
class PharosDeFi:
    async def get_prices(tokens: List[str]) -> Dict
    async def get_pool_info(pool_name: str) -> Dict
    async def get_all_pools() -> List[Dict]
    async def calculate_apy(pool_name: str) -> Dict
    async def get_protocols() -> List[Dict]
    async def get_protocol_info(protocol_name: str) -> Dict
    async def analyze_yield_opportunities() -> List[Dict]
    async def get_defi_stats() -> Dict
```

### 4. AI分析模块 (ai_analyzer.py)

**职责:**
- 交易模式分析
- 风险评估
- 投资建议生成

**接口:**

```python
class AIAnalyzer:
    async def analyze_transactions(transactions: List[Dict]) -> Dict
    async def get_ai_insights(address: str, transactions: List[Dict]) -> Dict
    def _detect_patterns(transactions: List[Dict]) -> List[str]
    def _calculate_risk(transactions: List[Dict]) -> RiskAssessment
    def _generate_recommendations(transactions: List[Dict], patterns: List[str]) -> List[str]
```

---

## 数据流

### 1. 查询余额流程

```
用户查询 → MCP Server → Skill.get_balance() → Blockchain.get_balance()
                                    ↓
                            返回余额数据
```

### 2. 交易分析流程

```
用户请求 → MCP Server → Skill.analyze_transactions() → AIAnalyzer.analyze_transactions()
                                    ↓
                            返回分析结果
```

### 3. 价格查询流程

```
用户查询 → MCP Server → Skill.get_defi_prices() → DeFi.get_prices()
                                    ↓
                            返回价格数据
```

---

## 技术选型

### 核心依赖

| 依赖 | 版本 | 用途 |
|------|------|------|
| Python | 3.10+ | 运行环境 |
| web3.py | 6.0+ | 区块链交互 |
| mcp | 0.1+ | MCP协议实现 |
| aiohttp | 3.8+ | HTTP客户端 |
| pytest | 7.0+ | 测试框架 |

### 设计决策

1. **异步设计**: 使用async/await支持高并发
2. **模块化**: 每个功能独立模块，便于维护和扩展
3. **Mock模式**: 支持无网络环境下的测试
4. **错误处理**: 统一的错误响应格式

### 性能考虑

1. **连接池**: 复用HTTP连接
2. **缓存**: 价格数据本地缓存
3. **批量查询**: 支持批量操作
4. **超时控制**: 所有网络请求设置超时

---

## 扩展性

### 添加新工具

1. 在`skill.py`中添加新方法
2. 在`get_tools()`中注册工具
3. 更新文档

### 添加新模块

1. 创建新模块文件
2. 在`skill.py`中初始化
3. 更新导入和导出

### 支持新链

1. 修改`blockchain.py`中的RPC配置
2. 调整交易构建逻辑
3. 更新测试用例

---

## 安全性

### 私钥管理

- 私钥不存储在代码中
- 使用环境变量配置
- 支持硬件钱包集成

### 输入验证

- 地址格式验证
- 金额范围检查
- 参数类型验证

### 错误处理

- 敏感信息不暴露
- 统一错误响应
- 日志记录

---

## 测试策略

### 单元测试

- 每个模块独立测试
- Mock外部依赖
- 覆盖核心功能

### 集成测试

- 模块间交互测试
- 端到端流程测试
- 错误场景测试

### 性能测试

- 并发请求测试
- 大数据量测试
- 响应时间测试

---

## 部署架构

### 本地开发

```bash
# 安装依赖
pip install -r requirements.txt

# 运行测试
pytest tests/

# 启动服务
python -m src.skill
```

### 生产部署

```bash
# Docker部署
docker build -t pharos-mcp-skill .
docker run -p 8080:8080 pharos-mcp-skill

# 环境变量
PHAROS_RPC_URL=https://rpc.pharosnetwork.xyz
```

---

## 监控和日志

### 日志级别

- DEBUG: 详细调试信息
- INFO: 一般信息
- WARNING: 警告信息
- ERROR: 错误信息

### 监控指标

- 请求响应时间
- 错误率
- 并发请求数
- 缓存命中率