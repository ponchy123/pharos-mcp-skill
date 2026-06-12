# Pharos MCP Skill

[![CI](https://github.com/username/pharos-mcp-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/username/pharos-mcp-skill/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

> AI Agent区块链交互技能包 - 为Pharos Network提供标准化的MCP Skill

## 功能特性

- 🔗 链上数据查询（余额、交易、事件）
- 💰 DeFi交互（价格、流动性、收益）
- 🤖 AI智能分析（模式识别、风险评估）
- 📡 MCP标准协议（兼容所有MCP客户端）
- ⚡ 高性能缓存机制
- 🛡️ 完善的输入验证
- 📊 结构化日志系统
- 🔄 速率限制保护

## 快速开始

### 环境要求

- Python 3.10+
- pip 或 poetry

### 安装

#### 方式1: 使用pip安装

```bash
# 克隆项目
git clone https://github.com/your-username/pharos-mcp-skill.git
cd pharos-mcp-skill

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
pip install -e .
```

#### 方式2: 使用Docker

```bash
# 构建镜像
docker build -t pharos-mcp-skill .

# 运行容器
docker run -p 8080:8080 pharos-mcp-skill
```

### 配置

1. 复制环境配置文件：
```bash
cp .env.example .env
```

2. 编辑`.env`文件，配置必要参数：
```env
# Pharos网络RPC URL
PHAROS_RPC_URL=https://rpc.pharosnetwork.xyz

# 日志级别
LOG_LEVEL=INFO

# 缓存TTL（秒）
CACHE_TTL=300
```

### 使用

```python
import asyncio
from src.skill import PharosMCPSkill

async def main():
    # 创建Skill实例
    skill = PharosMCPSkill()
    
    # 查询余额
    balance = await skill.get_balance("0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a")
    print(f"余额: {balance['balance']} {balance['token']}")
    
    # 查询交易
    transactions = await skill.get_transactions("0x...", limit=5)
    print(f"交易数量: {transactions['total']}")
    
    # 获取价格
    prices = await skill.get_defi_prices(["PROS", "USDC"])
    for token, info in prices['prices'].items():
        print(f"{token}: ${info['price']}")

# 运行
asyncio.run(main())
```

## MCP工具

| 工具名称 | 描述 | 参数 |
|----------|------|------|
| `pharos_get_balance` | 查询账户余额 | address, token? |
| `pharos_get_transactions` | 查询交易历史 | address, limit? |
| `pharos_get_defi_prices` | 获取DeFi价格 | tokens |
| `pharos_analyze_transactions` | AI交易分析 | address, period_days? |
| `pharos_build_transaction` | 构建交易 | to, value, token? |
| `pharos_watch_events` | 监听链上事件 | event_type, address? |

## 项目结构

```
pharos-mcp-skill/
├── README.md                    # 项目说明
├── requirements.txt             # Python依赖
├── setup.py                    # 安装脚本
├── Dockerfile                  # Docker配置
├── .env.example               # 环境配置模板
├── CONTRIBUTING.md             # 贡献指南
├── CHANGELOG.md                # 变更日志
├── LICENSE                     # 开源协议
├── src/                        # 源代码
│   ├── __init__.py
│   ├── skill.py               # MCP Skill主入口
│   ├── blockchain.py          # 区块链交互模块
│   ├── defi.py                # DeFi交互模块
│   ├── ai_analyzer.py         # AI分析模块
│   ├── config.py              # 配置管理
│   ├── logging_config.py      # 日志配置
│   ├── cache.py               # 缓存模块
│   ├── rate_limiter.py        # 速率限制
│   └── validation.py          # 输入验证
├── examples/                   # 使用示例
├── tests/                      # 测试代码
├── docs/                       # 文档
└── .github/                    # GitHub配置
```

## 开发指南

### 运行测试

```bash
# 运行所有测试
pytest tests/ -v

# 运行特定测试
pytest tests/test_blockchain.py -v

# 生成覆盖率报告
pytest tests/ --cov=src --cov-report=html
```

### 代码检查

```bash
# 代码风格检查
flake8 src/

# 类型检查
mypy src/

# 代码格式化
black src/
```

### 运行示例

```bash
# 基础使用示例
python examples/basic_usage.py

# DeFi分析示例
python examples/defi_analysis.py

# 交易监控示例
python examples/transaction_monitor.py
```

## API文档

[详细API文档](docs/api_reference.md)

## 架构设计

[架构设计文档](docs/architecture.md)

## 使用示例

[使用示例文档](docs/examples.md)

## 贡献指南

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md)

## 变更日志

查看 [CHANGELOG.md](CHANGELOG.md) 了解版本更新历史

## 许可证

MIT License - 查看 [LICENSE](LICENSE) 了解详情

## 支持

- 文档: [docs/](docs/)
- Issues: [GitHub Issues](https://github.com/your-username/pharos-mcp-skill/issues)
- Email: your.email@example.com

## 致谢

- [Pharos Network](https://pharosnetwork.xyz/)
- [MCP Protocol](https://modelcontextprotocol.io/)
- [Web3.py](https://web3py.readthedocs.io/)