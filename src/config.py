"""
配置管理模块
"""
import os
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

@dataclass
class Config:
    """配置类"""
    
    # Pharos网络配置
    rpc_url: str = os.getenv("PHAROS_RPC_URL", "https://rpc.pharosnetwork.xyz")
    
    # 日志配置
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    
    # 缓存配置
    cache_ttl: int = int(os.getenv("CACHE_TTL", "300"))
    
    # 速率限制配置
    rate_limit: int = int(os.getenv("RATE_LIMIT", "60"))
    
    # 功能开关
    ai_analysis_enabled: bool = os.getenv("AI_ANALYSIS_ENABLED", "true").lower() == "true"
    event_watching_enabled: bool = os.getenv("EVENT_WATCHING_ENABLED", "true").lower() == "true"
    
    # 开发模式
    debug: bool = os.getenv("DEBUG", "false").lower() == "true"
    
    # 链ID（Pharos测试网）
    chain_id: int = 7070
    
    # 默认代币配置
    default_token: str = "PROS"
    default_token_address: Optional[str] = None
    
    # 超时配置
    request_timeout: int = 30
    
    # 重试配置
    max_retries: int = 3
    retry_delay: float = 1.0
    
    @classmethod
    def from_env(cls) -> 'Config':
        """从环境变量创建配置"""
        return cls()
    
    def validate(self) -> bool:
        """验证配置有效性"""
        if not self.rpc_url:
            raise ValueError("RPC URL is required")
        
        if self.cache_ttl <= 0:
            raise ValueError("Cache TTL must be positive")
        
        if self.rate_limit <= 0:
            raise ValueError("Rate limit must be positive")
        
        return True
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            "rpc_url": self.rpc_url,
            "log_level": self.log_level,
            "cache_ttl": self.cache_ttl,
            "rate_limit": self.rate_limit,
            "ai_analysis_enabled": self.ai_analysis_enabled,
            "event_watching_enabled": self.event_watching_enabled,
            "debug": self.debug,
            "chain_id": self.chain_id,
            "default_token": self.default_token,
            "request_timeout": self.request_timeout,
            "max_retries": self.max_retries,
            "retry_delay": self.retry_delay
        }

# 全局配置实例
config = Config.from_env()