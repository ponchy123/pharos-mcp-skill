"""
工具函数模块测试
"""
import pytest
from src.utils import (
    format_address,
    validate_address,
    format_balance,
    format_usd,
    calculate_percentage_change,
    generate_mock_hash,
    generate_mock_address,
    timestamp_to_datetime,
    datetime_to_timestamp,
    safe_get,
    merge_dicts,
    truncate_string,
    calculate_risk_score,
    get_risk_level,
    format_gas,
    calculate_apr,
    calculate_compound_apy,
    validate_amount,
    validate_token_symbol,
    generate_api_key,
    hash_data,
    parse_json,
    to_json
)

class TestFormatAddress:
    """格式化地址测试"""
    
    def test_format_address_with_0x(self):
        """测试带0x前缀的地址"""
        address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
        result = format_address(address)
        assert result == "0x742d35cc6634c0532925a3b844bc9e7595f8be0a"
    
    def test_format_address_without_0x(self):
        """测试不带0x前缀的地址"""
        address = "742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
        result = format_address(address)
        assert result == "0x742d35cc6634c0532925a3b844bc9e7595f8be0a"

class TestValidateAddress:
    """验证地址测试"""
    
    def test_valid_address(self):
        """测试有效地址"""
        address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
        assert validate_address(address) is True
    
    def test_invalid_address_no_0x(self):
        """测试无效地址（没有0x前缀）"""
        address = "742d35Cc6634C0532925a3b844Bc9e7595f8bE0a"
        assert validate_address(address) is False
    
    def test_invalid_address_wrong_length(self):
        """测试无效地址（长度错误）"""
        address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE"
        assert validate_address(address) is False
    
    def test_invalid_address_non_hex(self):
        """测试无效地址（非十六进制）"""
        address = "0x742d35Cc6634C0532925a3b844Bc9e7595f8bG0a"
        assert validate_address(address) is False

class TestFormatBalance:
    """格式化余额测试"""
    
    def test_format_balance_small(self):
        """测试小余额"""
        assert format_balance(0.0001) == "0.000100"
    
    def test_format_balance_medium(self):
        """测试中等余额"""
        assert format_balance(0.5) == "0.5000"
    
    def test_format_balance_large(self):
        """测试大余额"""
        assert format_balance(100) == "100.00"
    
    def test_format_balance_very_large(self):
        """测试超大余额"""
        assert format_balance(1000000) == "1,000,000.00"

class TestFormatUsd:
    """格式化USD测试"""
    
    def test_format_usd_small(self):
        """测试小金额"""
        assert format_usd(0.5) == "$0.50"
    
    def test_format_usd_medium(self):
        """测试中等金额"""
        assert format_usd(100) == "$100.00"
    
    def test_format_usd_large(self):
        """测试大金额"""
        assert format_usd(10000) == "$10.0K"
    
    def test_format_usd_very_large(self):
        """测试超大金额"""
        assert format_usd(1000000) == "$1.0M"

class TestCalculatePercentageChange:
    """计算百分比变化测试"""
    
    def test_positive_change(self):
        """测试正向变化"""
        result = calculate_percentage_change(100, 150)
        assert result == 50.0
    
    def test_negative_change(self):
        """测试负向变化"""
        result = calculate_percentage_change(100, 50)
        assert result == -50.0
    
    def test_no_change(self):
        """测试无变化"""
        result = calculate_percentage_change(100, 100)
        assert result == 0.0
    
    def test_from_zero(self):
        """测试从零开始"""
        result = calculate_percentage_change(0, 100)
        assert result == 0.0

class TestGenerateMockData:
    """生成模拟数据测试"""
    
    def test_generate_mock_hash(self):
        """测试生成模拟哈希"""
        hash_value = generate_mock_hash()
        assert hash_value.startswith("0x")
        assert len(hash_value) == 66  # 0x + 64 characters
    
    def test_generate_mock_address(self):
        """测试生成模拟地址"""
        address = generate_mock_address()
        assert address.startswith("0x")
        assert len(address) == 42  # 0x + 40 characters

class TestTimestampConversion:
    """时间戳转换测试"""
    
    def test_timestamp_to_datetime(self):
        """测试时间戳转日期时间"""
        timestamp = 1686566400
        result = timestamp_to_datetime(timestamp)
        assert isinstance(result, str)
        assert "2023" in result
    
    def test_datetime_to_timestamp(self):
        """测试日期时间转时间戳"""
        dt_str = "2023-06-12T10:00:00"
        result = datetime_to_timestamp(dt_str)
        assert isinstance(result, int)
        assert result > 0

class TestSafeGet:
    """安全获取测试"""
    
    def test_safe_get_existing_key(self):
        """测试获取存在的键"""
        data = {"a": {"b": {"c": 123}}}
        result = safe_get(data, "a", "b", "c")
        assert result == 123
    
    def test_safe_get_missing_key(self):
        """测试获取不存在的键"""
        data = {"a": {"b": {"c": 123}}}
        result = safe_get(data, "a", "x", "c")
        assert result is None
    
    def test_safe_get_with_default(self):
        """测试获取不存在的键（带默认值）"""
        data = {"a": {"b": {"c": 123}}}
        result = safe_get(data, "a", "x", "c", default=456)
        assert result == 456

class TestMergeDicts:
    """合并字典测试"""
    
    def test_merge_dicts(self):
        """测试合并字典"""
        dict1 = {"a": 1, "b": 2}
        dict2 = {"b": 3, "c": 4}
        result = merge_dicts(dict1, dict2)
        assert result == {"a": 1, "b": 3, "c": 4}

class TestTruncateString:
    """截断字符串测试"""
    
    def test_truncate_short_string(self):
        """测试截断短字符串"""
        result = truncate_string("hello", 10)
        assert result == "hello"
    
    def test_truncate_long_string(self):
        """测试截断长字符串"""
        result = truncate_string("hello world this is a long string", 10)
        assert result == "hello w..."

class TestCalculateRiskScore:
    """计算风险分数测试"""
    
    def test_calculate_risk_score(self):
        """测试计算风险分数"""
        factors = {"factor1": 0.3, "factor2": 0.5}
        result = calculate_risk_score(factors)
        assert 0 <= result <= 100

class TestGetRiskLevel:
    """获取风险等级测试"""
    
    def test_low_risk(self):
        """测试低风险"""
        assert get_risk_level(10) == "low"
    
    def test_medium_risk(self):
        """测试中风险"""
        assert get_risk_level(50) == "medium"
    
    def test_high_risk(self):
        """测试高风险"""
        assert get_risk_level(80) == "high"

class TestFormatGas:
    """格式化Gas测试"""
    
    def test_format_gas_small(self):
        """测试小Gas值"""
        assert format_gas(500) == "500"
    
    def test_format_gas_medium(self):
        """测试中等Gas值"""
        assert format_gas(50000) == "50.0K"
    
    def test_format_gas_large(self):
        """测试大Gas值"""
        assert format_gas(1000000) == "1.0M"

class TestCalculateApr:
    """计算APR测试"""
    
    def test_calculate_apr(self):
        """测试计算APR"""
        result = calculate_apr(10.0)
        assert result == 9.5

class TestCalculateCompoundApy:
    """计算复利APY测试"""
    
    def test_calculate_compound_apy(self):
        """测试计算复利APY"""
        result = calculate_compound_apy(10.0, 365)
        assert result > 10.0

class TestValidateAmount:
    """验证金额测试"""
    
    def test_valid_amount(self):
        """测试有效金额"""
        assert validate_amount("100.5") is True
    
    def test_invalid_amount(self):
        """测试无效金额"""
        assert validate_amount("abc") is False

class TestValidateTokenSymbol:
    """验证代币符号测试"""
    
    def test_valid_symbol(self):
        """测试有效符号"""
        assert validate_token_symbol("PROS") is True
    
    def test_invalid_symbol(self):
        """测试无效符号"""
        assert validate_token_symbol("") is False

class TestGenerateApiKey:
    """生成API密钥测试"""
    
    def test_generate_api_key(self):
        """测试生成API密钥"""
        key = generate_api_key()
        assert len(key) == 64

class TestHashData:
    """哈希数据测试"""
    
    def test_hash_data(self):
        """测试哈希数据"""
        result = hash_data("test")
        assert len(result) == 64

class TestParseJson:
    """解析JSON测试"""
    
    def test_valid_json(self):
        """测试有效JSON"""
        result = parse_json('{"key": "value"}')
        assert result == {"key": "value"}
    
    def test_invalid_json(self):
        """测试无效JSON"""
        result = parse_json("invalid json")
        assert result is None

class TestToJson:
    """转换为JSON测试"""
    
    def test_to_json(self):
        """测试转换为JSON"""
        data = {"key": "value"}
        result = to_json(data)
        assert '"key": "value"' in result