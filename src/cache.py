"""
缓存模块
"""
import time
import hashlib
import json
from typing import Any, Optional, Dict
from functools import lru_cache
from .config import config

class Cache:
    """缓存类"""
    
    def __init__(self, ttl: Optional[int] = None):
        """
        初始化缓存
        
        Args:
            ttl: 缓存过期时间（秒）
        """
        self.ttl = ttl or config.cache_ttl
        self._cache: Dict[str, tuple] = {}
    
    def get(self, key: str) -> Optional[Any]:
        """
        获取缓存值
        
        Args:
            key: 缓存键
        
        Returns:
            缓存值，如果不存在或已过期则返回None
        """
        if key in self._cache:
            value, timestamp = self._cache[key]
            if time.time() - timestamp < self.ttl:
                return value
            else:
                # 缓存已过期，删除
                del self._cache[key]
        return None
    
    def set(self, key: str, value: Any):
        """
        设置缓存值
        
        Args:
            key: 缓存键
            value: 缓存值
        """
        self._cache[key] = (value, time.time())
    
    def delete(self, key: str):
        """
        删除缓存
        
        Args:
            key: 缓存键
        """
        if key in self._cache:
            del self._cache[key]
    
    def clear(self):
        """清空缓存"""
        self._cache.clear()
    
    def cleanup(self):
        """清理过期缓存"""
        current_time = time.time()
        expired_keys = [
            key for key, (_, timestamp) in self._cache.items()
            if current_time - timestamp >= self.ttl
        ]
        for key in expired_keys:
            del self._cache[key]
    
    @property
    def size(self) -> int:
        """缓存大小"""
        return len(self._cache)

class CacheManager:
    """缓存管理器"""
    
    def __init__(self):
        self._caches: Dict[str, Cache] = {}
    
    def get_cache(self, name: str, ttl: Optional[int] = None) -> Cache:
        """
        获取或创建缓存实例
        
        Args:
            name: 缓存名称
            ttl: 缓存过期时间
        
        Returns:
            缓存实例
        """
        if name not in self._caches:
            self._caches[name] = Cache(ttl)
        return self._caches[name]
    
    def clear_all(self):
        """清空所有缓存"""
        for cache in self._caches.values():
            cache.clear()
    
    def cleanup_all(self):
        """清理所有过期缓存"""
        for cache in self._caches.values():
            cache.cleanup()

def generate_cache_key(*args, **kwargs) -> str:
    """
    生成缓存键
    
    Args:
        *args: 位置参数
        **kwargs: 关键字参数
    
    Returns:
        缓存键
    """
    key_data = {
        "args": args,
        "kwargs": kwargs
    }
    key_str = json.dumps(key_data, sort_keys=True, default=str)
    return hashlib.md5(key_str.encode()).hexdigest()

# 全局缓存管理器
cache_manager = CacheManager()

# 装饰器：自动缓存函数结果
def cached(name: Optional[str] = None, ttl: Optional[int] = None):
    """
    缓存装饰器
    
    Args:
        name: 缓存名称
        ttl: 缓存过期时间
    """
    def decorator(func):
        cache_name = name or func.__name__
        
        def wrapper(*args, **kwargs):
            cache = cache_manager.get_cache(cache_name, ttl)
            cache_key = generate_cache_key(*args, **kwargs)
            
            # 尝试从缓存获取
            result = cache.get(cache_key)
            if result is not None:
                return result
            
            # 执行函数
            result = func(*args, **kwargs)
            
            # 存入缓存
            cache.set(cache_key, result)
            
            return result
        
        return wrapper
    return decorator

# 装饰器：异步缓存函数结果
def async_cached(name: Optional[str] = None, ttl: Optional[int] = None):
    """
    异步缓存装饰器
    
    Args:
        name: 缓存名称
        ttl: 缓存过期时间
    """
    def decorator(func):
        cache_name = name or func.__name__
        
        async def wrapper(*args, **kwargs):
            cache = cache_manager.get_cache(cache_name, ttl)
            cache_key = generate_cache_key(*args, **kwargs)
            
            # 尝试从缓存获取
            result = cache.get(cache_key)
            if result is not None:
                return result
            
            # 执行函数
            result = await func(*args, **kwargs)
            
            # 存入缓存
            cache.set(cache_key, result)
            
            return result
        
        return wrapper
    return decorator