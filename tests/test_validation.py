"""
输入验证模块测试
"""
import pytest
from src.validation import (
    validate_address,
    validate_token_address,
    validate_amount,
    validate_limit,
    validate_period_days,
    validate_event_type,
    validate_tokens,
    validate_kwargs,
    ValidationError,
    ValidationResult
)

class TestValidateAddress:
    """验证地址测试"""
    
    def test_valid_address(self):
        """测试有效地址"""
        result = validate_address("0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a")
        assert result.is_valid is True
        assert result.sanitized_value is not None
    
    def test_invalid_address_empty(self):
        """测试空地址"""
        result = validate_address("")
        assert result.is_valid is False
        assert "required" in result.errors[0].lower()
    
    def test_invalid_address_no_0x(self):
        """测试没有0x前缀的地址"""
        result = validate_address("742d35Cc6634C0532925a3b844Bc9e7595f8bE0a")
        assert result.is_valid is False
        assert "0x" in result.errors[0]
    
    def test_invalid_address_wrong_length(self):
        """测试长度错误的地址"""
        result = validate_address("0x742d35Cc6634C0532925a3b844Bc9e7595f8bE")
        assert result.is_valid is False
        assert "42" in result.errors[0]
    
    def test_invalid_address_non_hex(self):
        """测试非十六进制地址"""
        result = validate_address("0x742d35Cc6634C0532925a3b844Bc9e7595f8bG0a")
        assert result.is_valid is False
        assert "hexadecimal" in result.errors[0].lower()
    
    def test_invalid_address_not_string(self):
        """测试非字符串地址"""
        result = validate_address(12345)
        assert result.is_valid is False
        assert "string" in result.errors[0].lower()

class TestValidateTokenAddress:
    """验证代币地址测试"""
    
    def test_valid_token_address(self):
        """测试有效代币地址"""
        result = validate_token_address("0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a")
        assert result.is_valid is True
    
    def test_invalid_token_address(self):
        """测试无效代币地址"""
        result = validate_token_address("invalid")
        assert result.is_valid is False

class TestValidateAmount:
    """验证金额测试"""
    
    def test_valid_amount_string(self):
        """测试有效金额字符串"""
        result = validate_amount("100.5")
        assert result.is_valid is True
        assert result.sanitized_value == "100.5"
    
    def test_valid_amount_int(self):
        """测试有效金额整数"""
        result = validate_amount(100)
        assert result.is_valid is True
        assert result.sanitized_value == "100.0"
    
    def test_valid_amount_float(self):
        """测试有效金额浮点数"""
        result = validate_amount(100.5)
        assert result.is_valid is True
        assert result.sanitized_value == "100.5"
    
    def test_invalid_amount_none(self):
        """测试空金额"""
        result = validate_amount(None)
        assert result.is_valid is False
        assert "required" in result.errors[0].lower()
    
    def test_invalid_amount_string(self):
        """测试无效金额字符串"""
        result = validate_amount("abc")
        assert result.is_valid is False
        assert "invalid" in result.errors[0].lower()
    
    def test_invalid_amount_negative(self):
        """测试负数金额"""
        result = validate_amount("-100")
        assert result.is_valid is False
        assert "non-negative" in result.errors[0].lower()
    
    def test_invalid_amount_zero(self):
        """测试零金额"""
        result = validate_amount("0")
        assert result.is_valid is False
        assert "greater than 0" in result.errors[0].lower()

class TestValidateLimit:
    """验证限制数测试"""
    
    def test_valid_limit(self):
        """测试有效限制数"""
        result = validate_limit(10)
        assert result.is_valid is True
        assert result.sanitized_value == 10
    
    def test_valid_limit_string(self):
        """测试有效限制数字符串"""
        result = validate_limit("5")
        assert result.is_valid is True
        assert result.sanitized_value == 5
    
    def test_valid_limit_none(self):
        """测试空限制数"""
        result = validate_limit(None)
        assert result.is_valid is True
        assert result.sanitized_value == 10
    
    def test_invalid_limit_zero(self):
        """测试零限制数"""
        result = validate_limit(0)
        assert result.is_valid is False
        assert "at least 1" in result.errors[0].lower()
    
    def test_invalid_limit_too_large(self):
        """测试过大的限制数"""
        result = validate_limit(2000)
        assert result.is_valid is False
        assert "at most 1000" in result.errors[0].lower()
    
    def test_invalid_limit_string(self):
        """测试无效限制数字符串"""
        result = validate_limit("abc")
        assert result.is_valid is False
        assert "invalid" in result.errors[0].lower()

class TestValidatePeriodDays:
    """验证时间周期天数测试"""
    
    def test_valid_period(self):
        """测试有效周期"""
        result = validate_period_days(30)
        assert result.is_valid is True
        assert result.sanitized_value == 30
    
    def test_valid_period_string(self):
        """测试有效周期字符串"""
        result = validate_period_days("7")
        assert result.is_valid is True
        assert result.sanitized_value == 7
    
    def test_valid_period_none(self):
        """测试空周期"""
        result = validate_period_days(None)
        assert result.is_valid is True
        assert result.sanitized_value == 30
    
    def test_invalid_period_zero(self):
        """测试零周期"""
        result = validate_period_days(0)
        assert result.is_valid is False
        assert "at least 1" in result.errors[0].lower()
    
    def test_invalid_period_too_large(self):
        """测试过大的周期"""
        result = validate_period_days(400)
        assert result.is_valid is False
        assert "at most 365" in result.errors[0].lower()

class TestValidateEventType:
    """验证事件类型测试"""
    
    def test_valid_event_type(self):
        """测试有效事件类型"""
        result = validate_event_type("Transfer")
        assert result.is_valid is True
        assert result.sanitized_value == "Transfer"
    
    def test_invalid_event_type_empty(self):
        """测试空事件类型"""
        result = validate_event_type("")
        assert result.is_valid is False
        assert "required" in result.errors[0].lower()
    
    def test_invalid_event_type_value(self):
        """测试无效事件类型值"""
        result = validate_event_type("InvalidEvent")
        assert result.is_valid is False
        assert "invalid" in result.errors[0].lower()

class TestValidateTokens:
    """验证代币列表测试"""
    
    def test_valid_tokens(self):
        """测试有效代币列表"""
        result = validate_tokens(["PROS", "USDC"])
        assert result.is_valid is True
        assert result.sanitized_value == ["PROS", "USDC"]
    
    def test_valid_tokens_lowercase(self):
        """测试小写代币列表"""
        result = validate_tokens(["pros", "usdc"])
        assert result.is_valid is True
        assert result.sanitized_value == ["PROS", "USDC"]
    
    def test_invalid_tokens_empty(self):
        """测试空代币列表"""
        result = validate_tokens([])
        assert result.is_valid is False
        assert "required" in result.errors[0].lower()
    
    def test_invalid_tokens_too_many(self):
        """测试过多代币"""
        result = validate_tokens(["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K"])
        assert result.is_valid is False
        assert "10" in result.errors[0]
    
    def test_invalid_tokens_non_list(self):
        """测试非列表代币"""
        result = validate_tokens("PROS")
        assert result.is_valid is False
        assert "list" in result.errors[0].lower()

class TestValidateKwargs:
    """验证关键字参数测试"""
    
    def test_valid_kwargs(self):
        """测试有效关键字参数"""
        kwargs = {"address": "0x742d35Cc6634C0532925a3b844Bc9e7595f8bE0a", "limit": 10}
        rules = {"address": validate_address, "limit": validate_limit}
        result = validate_kwargs(kwargs, rules)
        assert result.is_valid is True
    
    def test_invalid_kwargs(self):
        """测试无效关键字参数"""
        kwargs = {"address": "invalid", "limit": 10}
        rules = {"address": validate_address, "limit": validate_limit}
        result = validate_kwargs(kwargs, rules)
        assert result.is_valid is False

if __name__ == "__main__":
    pytest.main([__file__, "-v"])