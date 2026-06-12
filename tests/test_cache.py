"""
缓存模块测试
"""
import pytest
import asyncio
import time
from src.cache import Cache, CacheManager, cached, async_cached, generate_cache_key, cache_manager

class TestCache:
    """缓存类测试"""
    
    def test_cache_init(self):
        """测试缓存初始化"""
        cache = Cache(ttl=60)
        assert cache.ttl == 60
        assert cache.size == 0
    
    def test_cache_set_get(self):
        """测试缓存设置和获取"""
        cache = Cache(ttl=60)
        cache.set("key1", "value1")
        result = cache.get("key1")
        assert result == "value1"
    
    def test_cache_get_nonexistent(self):
        """测试获取不存在的缓存"""
        cache = Cache(ttl=60)
        result = cache.get("nonexistent")
        assert result is None
    
    def test_cache_delete(self):
        """测试删除缓存"""
        cache = Cache(ttl=60)
        cache.set("key1", "value1")
        cache.delete("key1")
        result = cache.get("key1")
        assert result is None
    
    def test_cache_clear(self):
        """测试清空缓存"""
        cache = Cache(ttl=60)
        cache.set("key1", "value1")
        cache.set("key2", "value2")
        cache.clear()
        assert cache.size == 0
    
    def test_cache_cleanup(self):
        """测试清理过期缓存"""
        cache = Cache(ttl=1)  # 1秒过期
        cache.set("key1", "value1")
        time.sleep(1.5)  # 等待过期
        cache.cleanup()
        assert cache.size == 0
    
    def test_cache_size(self):
        """测试缓存大小"""
        cache = Cache(ttl=60)
        cache.set("key1", "value1")
        cache.set("key2", "value2")
        assert cache.size == 2

class TestCacheManager:
    """缓存管理器测试"""
    
    def test_get_cache(self):
        """测试获取缓存"""
        manager = CacheManager()
        cache1 = manager.get_cache("test1")
        cache2 = manager.get_cache("test1")
        assert cache1 is cache2
    
    def test_get_different_caches(self):
        """测试获取不同缓存"""
        manager = CacheManager()
        cache1 = manager.get_cache("test1")
        cache2 = manager.get_cache("test2")
        assert cache1 is not cache2
    
    def test_clear_all(self):
        """测试清空所有缓存"""
        manager = CacheManager()
        cache1 = manager.get_cache("test1")
        cache2 = manager.get_cache("test2")
        cache1.set("key1", "value1")
        cache2.set("key2", "value2")
        manager.clear_all()
        assert cache1.size == 0
        assert cache2.size == 0

class TestGenerateCacheKey:
    """生成缓存键测试"""
    
    def test_generate_cache_key(self):
        """测试生成缓存键"""
        key = generate_cache_key("arg1", "arg2", key1="value1")
        assert isinstance(key, str)
        assert len(key) == 32  # MD5 hash
    
    def test_generate_cache_key_same_args(self):
        """测试相同参数生成相同缓存键"""
        key1 = generate_cache_key("arg1", "arg2")
        key2 = generate_cache_key("arg1", "arg2")
        assert key1 == key2
    
    def test_generate_cache_key_different_args(self):
        """测试不同参数生成不同缓存键"""
        key1 = generate_cache_key("arg1", "arg2")
        key2 = generate_cache_key("arg1", "arg3")
        assert key1 != key2

class TestCachedDecorator:
    """缓存装饰器测试"""
    
    def test_cached_decorator(self):
        """测试缓存装饰器"""
        call_count = 0
        
        @cached(name="test_cache", ttl=60)
        def expensive_function(x):
            nonlocal call_count
            call_count += 1
            return x * 2
        
        result1 = expensive_function(5)
        result2 = expensive_function(5)
        
        assert result1 == 10
        assert result2 == 10
        assert call_count == 1  # 只调用了一次
    
    def test_cached_decorator_different_args(self):
        """测试缓存装饰器不同参数"""
        call_count = 0
        
        @cached(name="test_cache2", ttl=60)
        def expensive_function(x):
            nonlocal call_count
            call_count += 1
            return x * 2
        
        result1 = expensive_function(5)
        result2 = expensive_function(10)
        
        assert result1 == 10
        assert result2 == 20
        assert call_count == 2  # 调用了两次

class TestAsyncCachedDecorator:
    """异步缓存装饰器测试"""
    
    @pytest.mark.asyncio
    async def test_async_cached_decorator(self):
        """测试异步缓存装饰器"""
        call_count = 0
        
        @async_cached(name="test_async_cache", ttl=60)
        async def expensive_function(x):
            nonlocal call_count
            call_count += 1
            return x * 2
        
        result1 = await expensive_function(5)
        result2 = await expensive_function(5)
        
        assert result1 == 10
        assert result2 == 10
        assert call_count == 1  # 只调用了一次

class TestGlobalCacheManager:
    """全局缓存管理器测试"""
    
    def test_global_cache_manager(self):
        """测试全局缓存管理器"""
        cache = cache_manager.get_cache("global_test")
        cache.set("key", "value")
        result = cache.get("key")
        assert result == "value"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])