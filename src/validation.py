"""
输入验证模块
"""
import re
from typing import Any, Dict, Optional, Union, Callable
from dataclasses import dataclass

class ValidationError(Exception):
    """验证错误异常"""
    
    def __init__(self, message: str, field: Optional[str] = None):
        super().__init__(message)
        self.field = field

@dataclass
class ValidationResult:
    """验证结果"""
    is_valid: bool
    errors: list
    sanitized_value: Any = None

def validate_address(address: str) -> ValidationResult:
    """
    验证以太坊地址格式
    
    Args:
        address: 要验证的地址
    
    Returns:
        验证结果
    """
    errors = []
    
    if not address:
        errors.append("Address is required")
        return ValidationResult(is_valid=False, errors=errors)
    
    if not isinstance(address, str):
        errors.append("Address must be a string")
        return ValidationResult(is_valid=False, errors=errors)
    
    # 检查是否以0x开头
    if not address.startswith("0x"):
        errors.append("Address must start with 0x")
        return ValidationResult(is_valid=False, errors=errors)
    
    # 检查长度
    if len(address) != 42:
        errors.append(f"Address must be 42 characters long, got {len(address)}")
        return ValidationResult(is_valid=False, errors=errors)
    
    # 检查是否为有效的十六进制
    try:
        int(address, 16)
    except ValueError:
        errors.append("Address must contain only hexadecimal characters")
        return ValidationResult(is_valid=False, errors=errors)
    
    # 转换为checksum地址
    try:
        from web3 import Web3
        checksum_address = Web3.to_checksum_address(address)
        return ValidationResult(is_valid=True, errors=[], sanitized_value=checksum_address)
    except Exception:
        # 如果web3不可用，返回原始地址
        return ValidationResult(is_valid=True, errors=[], sanitized_value=address.lower())

def validate_token_address(token_address: str) -> ValidationResult:
    """
    验证代币合约地址
    
    Args:
        token_address: 要验证的代币地址
    
    Returns:
        验证结果
    """
    return validate_address(token_address)

def validate_amount(amount: Union[str, int, float]) -> ValidationResult:
    """
    验证金额
    
    Args:
        amount: 要验证的金额
    
    Returns:
        验证结果
    """
    errors = []
    
    if amount is None:
        errors.append("Amount is required")
        return ValidationResult(is_valid=False, errors=errors)
    
    try:
        amount_float = float(amount)
    except (ValueError, TypeError):
        errors.append(f"Invalid amount format: {amount}")
        return ValidationResult(is_valid=False, errors=errors)
    
    if amount_float < 0:
        errors.append("Amount must be non-negative")
        return ValidationResult(is_valid=False, errors=errors)
    
    if amount_float == 0:
        errors.append("Amount must be greater than 0")
        return ValidationResult(is_valid=False, errors=errors)
    
    return ValidationResult(is_valid=True, errors=[], sanitized_value=str(amount_float))

def validate_limit(limit: Union[str, int]) -> ValidationResult:
    """
    验证查询限制数
    
    Args:
        limit: 要验证的限制数
    
    Returns:
        验证结果
    """
    errors = []
    
    if limit is None:
        return ValidationResult(is_valid=True, errors=[], sanitized_value=10)
    
    try:
        limit_int = int(limit)
    except (ValueError, TypeError):
        errors.append(f"Invalid limit format: {limit}")
        return ValidationResult(is_valid=False, errors=errors)
    
    if limit_int < 1:
        errors.append("Limit must be at least 1")
        return ValidationResult(is_valid=False, errors=errors)
    
    if limit_int > 1000:
        errors.append("Limit must be at most 1000")
        return ValidationResult(is_valid=False, errors=errors)
    
    return ValidationResult(is_valid=True, errors=[], sanitized_value=limit_int)

def validate_period_days(period_days: Union[str, int]) -> ValidationResult:
    """
    验证时间周期天数
    
    Args:
        period_days: 要验证的天数
    
    Returns:
        验证结果
    """
    errors = []
    
    if period_days is None:
        return ValidationResult(is_valid=True, errors=[], sanitized_value=30)
    
    try:
        days_int = int(period_days)
    except (ValueError, TypeError):
        errors.append(f"Invalid period_days format: {period_days}")
        return ValidationResult(is_valid=False, errors=errors)
    
    if days_int < 1:
        errors.append("Period must be at least 1 day")
        return ValidationResult(is_valid=False, errors=errors)
    
    if days_int > 365:
        errors.append("Period must be at most 365 days")
        return ValidationResult(is_valid=False, errors=errors)
    
    return ValidationResult(is_valid=True, errors=[], sanitized_value=days_int)

def validate_event_type(event_type: str) -> ValidationResult:
    """
    验证事件类型
    
    Args:
        event_type: 要验证的事件类型
    
    Returns:
        验证结果
    """
    errors = []
    
    if not event_type:
        errors.append("Event type is required")
        return ValidationResult(is_valid=False, errors=errors)
    
    valid_event_types = ["Transfer", "Approval", "Swap", "Mint", "Burn"]
    if event_type not in valid_event_types:
        errors.append(f"Invalid event type. Must be one of: {', '.join(valid_event_types)}")
        return ValidationResult(is_valid=False, errors=errors)
    
    return ValidationResult(is_valid=True, errors=[], sanitized_value=event_type)

def validate_tokens(tokens: list) -> ValidationResult:
    """
    验证代币列表
    
    Args:
        tokens: 要验证的代币列表
    
    Returns:
        验证结果
    """
    errors = []
    
    if not tokens:
        errors.append("Tokens list is required")
        return ValidationResult(is_valid=False, errors=errors)
    
    if not isinstance(tokens, list):
        errors.append("Tokens must be a list")
        return ValidationResult(is_valid=False, errors=errors)
    
    if len(tokens) == 0:
        errors.append("Tokens list cannot be empty")
        return ValidationResult(is_valid=False, errors=errors)
    
    if len(tokens) > 10:
        errors.append("Tokens list cannot contain more than 10 items")
        return ValidationResult(is_valid=False, errors=errors)
    
    # 验证每个代币符号
    for token in tokens:
        if not isinstance(token, str):
            errors.append(f"Token must be a string: {token}")
        elif len(token) == 0:
            errors.append("Token symbol cannot be empty")
        elif len(token) > 10:
            errors.append(f"Token symbol too long: {token}")
    
    if errors:
        return ValidationResult(is_valid=False, errors=errors)
    
    return ValidationResult(is_valid=True, errors=[], sanitized_value=[t.upper() for t in tokens])

def validate_kwargs(kwargs: Dict[str, Any], validation_rules: Dict[str, Callable]) -> ValidationResult:
    """
    验证关键字参数
    
    Args:
        kwargs: 要验证的关键字参数
        validation_rules: 验证规则字典
    
    Returns:
        验证结果
    """
    all_errors = []
    sanitized_kwargs = {}
    
    for field, validator in validation_rules.items():
        value = kwargs.get(field)
        
        if value is not None:
            result = validator(value)
            if not result.is_valid:
                all_errors.extend([f"{field}: {error}" for error in result.errors])
            else:
                sanitized_kwargs[field] = result.sanitized_value
        else:
            sanitized_kwargs[field] = value
    
    if all_errors:
        return ValidationResult(is_valid=False, errors=all_errors)
    
    return ValidationResult(is_valid=True, errors=[], sanitized_value=sanitized_kwargs)