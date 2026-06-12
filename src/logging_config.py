"""
日志配置模块
"""
import logging
import sys
from typing import Optional
from .config import config

def setup_logging(
    level: Optional[str] = None,
    format: Optional[str] = None
) -> logging.Logger:
    """
    设置日志配置
    
    Args:
        level: 日志级别
        format: 日志格式
    
    Returns:
        配置好的logger
    """
    if level is None:
        level = config.log_level
    
    if format is None:
        format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # 配置根日志器
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format=format,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("pharos_mcp_skill.log", encoding="utf-8")
        ]
    )
    
    # 获取项目日志器
    logger = logging.getLogger("pharos_mcp_skill")
    
    # 设置第三方库日志级别
    logging.getLogger("web3").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    
    return logger

# 创建全局日志器
logger = setup_logging()

class Logger:
    """日志包装器"""
    
    def __init__(self, name: str):
        self.logger = logging.getLogger(f"pharos_mcp_skill.{name}")
    
    def debug(self, message: str, *args, **kwargs):
        """调试日志"""
        self.logger.debug(message, *args, **kwargs)
    
    def info(self, message: str, *args, **kwargs):
        """信息日志"""
        self.logger.info(message, *args, **kwargs)
    
    def warning(self, message: str, *args, **kwargs):
        """警告日志"""
        self.logger.warning(message, *args, **kwargs)
    
    def error(self, message: str, *args, **kwargs):
        """错误日志"""
        self.logger.error(message, *args, **kwargs)
    
    def critical(self, message: str, *args, **kwargs):
        """严重错误日志"""
        self.logger.critical(message, *args, **kwargs)
    
    def exception(self, message: str, *args, **kwargs):
        """异常日志"""
        self.logger.exception(message, *args, **kwargs)