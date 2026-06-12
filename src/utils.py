"""
工具函数模块
"""
import hashlib
import json
from typing import Any, Dict, Optional
from datetime import datetime

def format_address(address: str) -> str:
    """格式化地址"""
    if not address.startswith("0x"):
        address = "0x" + address
    return address.lower()

def validate_address(address: str) -> bool:
    """验证地址格式"""
    if not address.startswith("0x"):
        return False
    if len(address) != 42:
        return False
    try:
        int(address, 16)
        return True
    except ValueError:
        return False

def format_balance(balance: float, decimals: int = 18) -> str:
    """格式化余额显示"""
    if balance < 0.001:
        return f"{balance:.6f}"
    elif balance < 1:
        return f"{balance:.4f}"
    elif balance < 1000:
        return f"{balance:.2f}"
    else:
        return f"{balance:,.2f}"

def format_usd(amount: float) -> str:
    """格式化USD金额"""
    if amount < 1:
        return f"${amount:.2f}"
    elif amount < 1000:
        return f"${amount:,.2f}"
    elif amount < 1000000:
        return f"${amount/1000:.1f}K"
    else:
        return f"${amount/1000000:.1f}M"

def calculate_percentage_change(old_value: float, new_value: float) -> float:
    """计算百分比变化"""
    if old_value == 0:
        return 0
    return ((new_value - old_value) / old_value) * 100

def generate_mock_hash() -> str:
    """生成模拟交易哈希"""
    import random
    return "0x" + ''.join(random.choices('0123456789abcdef', k=64))

def generate_mock_address() -> str:
    """生成模拟地址"""
    import random
    return "0x" + ''.join(random.choices('0123456789abcdef', k=40))

def timestamp_to_datetime(timestamp: int) -> str:
    """时间戳转日期时间"""
    return datetime.fromtimestamp(timestamp).isoformat()

def datetime_to_timestamp(dt_str: str) -> int:
    """日期时间转时间戳"""
    return int(datetime.fromisoformat(dt_str).timestamp())

def safe_get(data: Dict, *keys, default=None) -> Any:
    """安全获取嵌套字典值"""
    current = data
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current

def merge_dicts(dict1: Dict, dict2: Dict) -> Dict:
    """合并字典"""
    result = dict1.copy()
    result.update(dict2)
    return result

def truncate_string(s: str, max_length: int = 50) -> str:
    """截断字符串"""
    if len(s) <= max_length:
        return s
    return s[:max_length-3] + "..."

def calculate_risk_score(factors: Dict[str, float]) -> int:
    """计算风险分数"""
    total = sum(factors.values())
    return min(100, max(0, int(total * 100)))

def get_risk_level(score: int) -> str:
    """获取风险等级"""
    if score < 30:
        return "low"
    elif score < 70:
        return "medium"
    else:
        return "high"

def format_gas(gas: int) -> str:
    """格式化Gas"""
    if gas < 1000:
        return str(gas)
    elif gas < 1000000:
        return f"{gas/1000:.1f}K"
    else:
        return f"{gas/1000000:.1f}M"

def calculate_apr(apy: float) -> float:
    """计算APR（年化收益率）"""
    # APR = APY * 0.95（简化计算）
    return apy * 0.95

def calculate_compound_apy(apr: float, compounds_per_year: int = 365) -> float:
    """计算复利APY"""
    return ((1 + apr/100/compounds_per_year) ** compounds_per_year - 1) * 100

def validate_amount(amount: str) -> bool:
    """验证金额格式"""
    try:
        float(amount)
        return True
    except ValueError:
        return False

def validate_token_symbol(symbol: str) -> bool:
    """验证代币符号"""
    return len(symbol) > 0 and len(symbol) <= 10

def generate_api_key() -> str:
    """生成API密钥"""
    import secrets
    return secrets.token_hex(32)

def hash_data(data: str) -> str:
    """哈希数据"""
    return hashlib.sha256(data.encode()).hexdigest()

def parse_json(json_str: str) -> Optional[Dict]:
    """解析JSON字符串"""
    try:
        return json.loads(json_str)
    except json.JSONDecodeError:
        return None

def to_json(data: Any) -> str:
    """转换为JSON字符串"""
    return json.dumps(data, indent=2, default=str)