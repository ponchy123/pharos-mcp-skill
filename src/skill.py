"""
Pharos MCP Skill - MCP协议实现主入口
"""
import asyncio
import json
from typing import Any, Dict, List, Optional, Callable
from dataclasses import dataclass
from abc import ABC, abstractmethod

from .config import config
from .logging_config import Logger
from .cache import async_cached, cache_manager
from .rate_limiter import rate_limit, RateLimitExceeded
from .validation import (
    validate_address, validate_amount, validate_limit,
    validate_period_days, validate_event_type, validate_tokens,
    ValidationError
)

logger = Logger("skill")

@dataclass
class Tool:
    """MCP工具定义"""
    name: str
    description: str
    parameters: Dict[str, Any]
    handler: Callable

class Server:
    """MCP服务器"""
    
    def __init__(self, name: str):
        self.name = name
        self.tools: List[Tool] = []
        self.logger = Logger("server")
        
    def tool(self, name: str, description: str, parameters: Dict[str, Any]):
        """工具装饰器"""
        def decorator(func):
            tool = Tool(
                name=name,
                description=description,
                parameters=parameters,
                handler=func
            )
            self.tools.append(tool)
            self.logger.info(f"Registered tool: {name}")
            return func
        return decorator
    
    async def run(self):
        """运行MCP服务器"""
        self.logger.info(f"Starting {self.name} MCP Server...")
        self.logger.info(f"Registered tools: {[t.name for t in self.tools]}")
        
        # 模拟MCP服务器运行
        while True:
            await asyncio.sleep(1)

class PharosMCPSkill:
    """Pharos MCP Skill主类"""
    
    def __init__(self, rpc_url: Optional[str] = None):
        self.rpc_url = rpc_url or config.rpc_url
        self.blockchain = None
        self.defi = None
        self.ai_analyzer = None
        self._init_modules()
        
    def _init_modules(self):
        """初始化子模块"""
        try:
            from .blockchain import PharosBlockchain
            from .defi import PharosDeFi
            from .ai_analyzer import AIAnalyzer
            
            self.blockchain = PharosBlockchain(self.rpc_url)
            self.defi = PharosDeFi(self.blockchain)
            self.ai_analyzer = AIAnalyzer()
            logger.info("All modules initialized successfully")
        except ImportError as e:
            logger.warning(f"Could not import some modules: {e}")
        except Exception as e:
            logger.error(f"Error initializing modules: {e}")
    
    @async_cached(name="balance", ttl=60)
    @rate_limit()
    async def get_balance(self, address: str, token: Optional[str] = None) -> Dict[str, Any]:
        """查询账户余额"""
        # 输入验证
        address_result = validate_address(address)
        if not address_result.is_valid:
            return {"error": f"Invalid address: {', '.join(address_result.errors)}"}
        
        address = address_result.sanitized_value
        
        if token:
            token_result = validate_address(token)
            if not token_result.is_valid:
                return {"error": f"Invalid token address: {', '.join(token_result.errors)}"}
            token = token_result.sanitized_value
        
        try:
            if self.blockchain:
                return await self.blockchain.get_balance(address, token)
            return {
                "address": address,
                "balance": "0",
                "token": token or "PROS",
                "usd_value": "0",
                "error": "Blockchain module not initialized"
            }
        except Exception as e:
            logger.error(f"Error getting balance: {e}")
            return {"error": str(e)}
    
    @async_cached(name="transactions", ttl=30)
    @rate_limit()
    async def get_transactions(self, address: str, limit: int = 10) -> Dict[str, Any]:
        """查询交易历史"""
        # 输入验证
        address_result = validate_address(address)
        if not address_result.is_valid:
            return {"error": f"Invalid address: {', '.join(address_result.errors)}"}
        
        address = address_result.sanitized_value
        
        limit_result = validate_limit(limit)
        if not limit_result.is_valid:
            return {"error": f"Invalid limit: {', '.join(limit_result.errors)}"}
        
        limit = limit_result.sanitized_value
        
        try:
            if self.blockchain:
                return await self.blockchain.get_transactions(address, limit)
            return {
                "transactions": [],
                "total": 0,
                "address": address,
                "error": "Blockchain module not initialized"
            }
        except Exception as e:
            logger.error(f"Error getting transactions: {e}")
            return {"error": str(e)}
    
    @async_cached(name="prices", ttl=60)
    @rate_limit()
    async def get_defi_prices(self, tokens: List[str]) -> Dict[str, Any]:
        """获取DeFi价格数据"""
        # 输入验证
        tokens_result = validate_tokens(tokens)
        if not tokens_result.is_valid:
            return {"error": f"Invalid tokens: {', '.join(tokens_result.errors)}"}
        
        tokens = tokens_result.sanitized_value
        
        try:
            if self.defi:
                return await self.defi.get_prices(tokens)
            return {
                "prices": {},
                "timestamp": "2026-06-12T10:00:00Z",
                "error": "DeFi module not initialized"
            }
        except Exception as e:
            logger.error(f"Error getting DeFi prices: {e}")
            return {"error": str(e)}
    
    @async_cached(name="analysis", ttl=300)
    @rate_limit()
    async def analyze_transactions(self, address: str, period_days: int = 30) -> Dict[str, Any]:
        """分析交易模式"""
        # 输入验证
        address_result = validate_address(address)
        if not address_result.is_valid:
            return {"error": f"Invalid address: {', '.join(address_result.errors)}"}
        
        address = address_result.sanitized_value
        
        period_result = validate_period_days(period_days)
        if not period_result.is_valid:
            return {"error": f"Invalid period_days: {', '.join(period_result.errors)}"}
        
        period_days = period_result.sanitized_value
        
        try:
            if not self.ai_analyzer:
                return {"error": "AI analyzer not initialized"}
            
            # 获取交易历史
            tx_result = await self.get_transactions(address, limit=100)
            transactions = tx_result.get('transactions', [])
            
            # 调用AI分析器
            analysis = await self.ai_analyzer.analyze_transactions(transactions)
            analysis["address"] = address
            analysis["period_days"] = period_days
            
            return analysis
        except Exception as e:
            logger.error(f"Error analyzing transactions: {e}")
            return {"error": str(e)}
    
    @rate_limit()
    async def build_transaction(self, to: str, value: str, token: Optional[str] = None) -> Dict[str, Any]:
        """构建交易"""
        # 输入验证
        to_result = validate_address(to)
        if not to_result.is_valid:
            return {"error": f"Invalid recipient address: {', '.join(to_result.errors)}"}
        
        to = to_result.sanitized_value
        
        value_result = validate_amount(value)
        if not value_result.is_valid:
            return {"error": f"Invalid amount: {', '.join(value_result.errors)}"}
        
        value = value_result.sanitized_value
        
        if token:
            token_result = validate_address(token)
            if not token_result.is_valid:
                return {"error": f"Invalid token address: {', '.join(token_result.errors)}"}
            token = token_result.sanitized_value
        
        try:
            if self.blockchain:
                return await self.blockchain.build_transaction(to, value, token)
            return {
                "transaction": {
                    "to": to,
                    "value": value,
                    "gas_estimate": "21000"
                },
                "signing_required": True,
                "error": "Blockchain module not initialized"
            }
        except Exception as e:
            logger.error(f"Error building transaction: {e}")
            return {"error": str(e)}
    
    @rate_limit()
    async def watch_events(self, event_type: str, address: Optional[str] = None) -> Dict[str, Any]:
        """监听链上事件"""
        # 输入验证
        event_type_result = validate_event_type(event_type)
        if not event_type_result.is_valid:
            return {"error": f"Invalid event type: {', '.join(event_type_result.errors)}"}
        
        event_type = event_type_result.sanitized_value
        
        if address:
            address_result = validate_address(address)
            if not address_result.is_valid:
                return {"error": f"Invalid address: {', '.join(address_result.errors)}"}
            address = address_result.sanitized_value
        
        try:
            if not config.event_watching_enabled:
                return {
                    "events": [],
                    "watching": False,
                    "event_type": event_type,
                    "address": address,
                    "message": "Event watching is disabled"
                }
            
            # TODO: 实现真实的事件监听
            return {
                "events": [],
                "watching": True,
                "event_type": event_type,
                "address": address,
                "message": "Event watching started (mock mode)"
            }
        except Exception as e:
            logger.error(f"Error watching events: {e}")
            return {"error": str(e)}
    
    def get_tools(self) -> List[Tool]:
        """获取所有可用工具"""
        return [
            Tool(
                name="pharos_get_balance",
                description="查询Pharos网络上指定地址的代币余额",
                parameters={
                    "address": {"type": "string", "description": "要查询的账户地址"},
                    "token": {"type": "string", "description": "代币合约地址(可选)", "default": None}
                },
                handler=self.get_balance
            ),
            Tool(
                name="pharos_get_transactions",
                description="查询指定地址的交易历史记录",
                parameters={
                    "address": {"type": "string", "description": "要查询的账户地址"},
                    "limit": {"type": "integer", "description": "返回的交易数量", "default": 10}
                },
                handler=self.get_transactions
            ),
            Tool(
                name="pharos_get_defi_prices",
                description="获取Pharos DeFi生态中的代币价格",
                parameters={
                    "tokens": {"type": "array", "items": {"type": "string"}, "description": "要查询价格的代币列表"}
                },
                handler=self.get_defi_prices
            ),
            Tool(
                name="pharos_analyze_transactions",
                description="分析交易历史，识别模式和风险",
                parameters={
                    "address": {"type": "string", "description": "要分析的账户地址"},
                    "period_days": {"type": "integer", "description": "分析的时间范围(天)", "default": 30}
                },
                handler=self.analyze_transactions
            ),
            Tool(
                name="pharos_build_transaction",
                description="构建Pharos网络交易",
                parameters={
                    "to": {"type": "string", "description": "接收方地址"},
                    "value": {"type": "string", "description": "转账金额"},
                    "token": {"type": "string", "description": "代币合约地址(可选)"}
                },
                handler=self.build_transaction
            ),
            Tool(
                name="pharos_watch_events",
                description="监听Pharos网络上的特定事件",
                parameters={
                    "event_type": {"type": "string", "description": "要监听的事件类型"},
                    "address": {"type": "string", "description": "相关地址(可选)"}
                },
                handler=self.watch_events
            )
        ]

def create_mcp_server() -> Server:
    """创建MCP服务器并注册工具"""
    skill = PharosMCPSkill()
    server = Server("pharos-mcp-skill")
    
    @server.tool(
        name="pharos_get_balance",
        description="查询Pharos网络上指定地址的代币余额",
        parameters={
            "address": {"type": "string", "description": "要查询的账户地址"},
            "token": {"type": "string", "description": "代币合约地址(可选)", "default": None}
        }
    )
    async def get_balance(address: str, token: Optional[str] = None) -> Dict[str, Any]:
        return await skill.get_balance(address, token)
    
    @server.tool(
        name="pharos_get_transactions",
        description="查询指定地址的交易历史记录",
        parameters={
            "address": {"type": "string", "description": "要查询的账户地址"},
            "limit": {"type": "integer", "description": "返回的交易数量", "default": 10}
        }
    )
    async def get_transactions(address: str, limit: int = 10) -> Dict[str, Any]:
        return await skill.get_transactions(address, limit)
    
    @server.tool(
        name="pharos_get_defi_prices",
        description="获取Pharos DeFi生态中的代币价格",
        parameters={
            "tokens": {"type": "array", "items": {"type": "string"}, "description": "要查询价格的代币列表"}
        }
    )
    async def get_defi_prices(tokens: List[str]) -> Dict[str, Any]:
        return await skill.get_defi_prices(tokens)
    
    @server.tool(
        name="pharos_analyze_transactions",
        description="分析交易历史，识别模式和风险",
        parameters={
            "address": {"type": "string", "description": "要分析的账户地址"},
            "period_days": {"type": "integer", "description": "分析的时间范围(天)", "default": 30}
        }
    )
    async def analyze_transactions(address: str, period_days: int = 30) -> Dict[str, Any]:
        return await skill.analyze_transactions(address, period_days)
    
    @server.tool(
        name="pharos_build_transaction",
        description="构建Pharos网络交易",
        parameters={
            "to": {"type": "string", "description": "接收方地址"},
            "value": {"type": "string", "description": "转账金额"},
            "token": {"type": "string", "description": "代币合约地址(可选)"}
        }
    )
    async def build_transaction(to: str, value: str, token: Optional[str] = None) -> Dict[str, Any]:
        return await skill.build_transaction(to, value, token)
    
    @server.tool(
        name="pharos_watch_events",
        description="监听Pharos网络上的特定事件",
        parameters={
            "event_type": {"type": "string", "description": "要监听的事件类型"},
            "address": {"type": "string", "description": "相关地址(可选)"}
        }
    )
    async def watch_events(event_type: str, address: Optional[str] = None) -> Dict[str, Any]:
        return await skill.watch_events(event_type, address)
    
    return server

if __name__ == "__main__":
    server = create_mcp_server()
    asyncio.run(server.run())