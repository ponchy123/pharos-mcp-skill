"""
速率限制模块
"""
import time
import threading
from typing import Dict, Optional
from functools import wraps
from .config import config

class RateLimiter:
    """速率限制器"""
    
    def __init__(self, max_requests: Optional[int] = None, window_seconds: int = 60):
        """
        初始化速率限制器
        
        Args:
            max_requests: 最大请求数
            window_seconds: 时间窗口（秒）
        """
        self.max_requests = max_requests or config.rate_limit
        self.window_seconds = window_seconds
        self._requests: Dict[str, list] = {}
        self._lock = threading.Lock()
    
    def _get_client_id(self, client_id: Optional[str] = None) -> str:
        """获取客户端ID"""
        return client_id or "default"
    
    def _cleanup_old_requests(self, client_id: str):
        """清理过期请求"""
        current_time = time.time()
        if client_id in self._requests:
            self._requests[client_id] = [
                timestamp for timestamp in self._requests[client_id]
                if current_time - timestamp < self.window_seconds
            ]
    
    def is_allowed(self, client_id: Optional[str] = None) -> bool:
        """
        检查是否允许请求
        
        Args:
            client_id: 客户端ID
        
        Returns:
            是否允许请求
        """
        with self._lock:
            client_id = self._get_client_id(client_id)
            self._cleanup_old_requests(client_id)
            
            if client_id not in self._requests:
                self._requests[client_id] = []
            
            if len(self._requests[client_id]) < self.max_requests:
                self._requests[client_id].append(time.time())
                return True
            
            return False
    
    def get_remaining_requests(self, client_id: Optional[str] = None) -> int:
        """
        获取剩余请求数
        
        Args:
            client_id: 客户端ID
        
        Returns:
            剩余请求数
        """
        with self._lock:
            client_id = self._get_client_id(client_id)
            self._cleanup_old_requests(client_id)
            
            if client_id not in self._requests:
                return self.max_requests
            
            return max(0, self.max_requests - len(self._requests[client_id]))
    
    def get_reset_time(self, client_id: Optional[str] = None) -> float:
        """
        获取重置时间（秒）
        
        Args:
            client_id: 客户端ID
        
        Returns:
            重置时间
        """
        with self._lock:
            client_id = self._get_client_id(client_id)
            self._cleanup_old_requests(client_id)
            
            if client_id not in self._requests or not self._requests[client_id]:
                return 0
            
            oldest_request = min(self._requests[client_id])
            return max(0, self.window_seconds - (time.time() - oldest_request))
    
    def reset(self, client_id: Optional[str] = None):
        """
        重置速率限制
        
        Args:
            client_id: 客户端ID
        """
        with self._lock:
            client_id = self._get_client_id(client_id)
            if client_id in self._requests:
                del self._requests[client_id]

class RateLimitExceeded(Exception):
    """速率限制超出异常"""
    
    def __init__(self, message: str = "Rate limit exceeded", retry_after: float = 0):
        super().__init__(message)
        self.retry_after = retry_after

# 全局速率限制器
rate_limiter = RateLimiter()

def rate_limit(client_id: Optional[str] = None):
    """
    速率限制装饰器
    
    Args:
        client_id: 客户端ID
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            if not rate_limiter.is_allowed(client_id):
                retry_after = rate_limiter.get_reset_time(client_id)
                raise RateLimitExceeded(
                    f"Rate limit exceeded. Retry after {retry_after:.1f} seconds",
                    retry_after=retry_after
                )
            return await func(*args, **kwargs)
        return wrapper
    return decorator

def async_rate_limit(client_id: Optional[str] = None):
    """
    异步速率限制装饰器
    
    Args:
        client_id: 客户端ID
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            if not rate_limiter.is_allowed(client_id):
                retry_after = rate_limiter.get_reset_time(client_id)
                raise RateLimitExceeded(
                    f"Rate limit exceeded. Retry after {retry_after:.1f} seconds",
                    retry_after=retry_after
                )
            return await func(*args, **kwargs)
        return wrapper
    return decorator