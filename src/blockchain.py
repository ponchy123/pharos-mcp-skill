"""
Pharos区块链交互模块
"""
import asyncio
from typing import Any, Dict, List, Optional
from dataclasses import dataclass

@dataclass
class Transaction:
    """交易数据类"""
    hash: str
    from_address: str
    to_address: str
    value: str
    gas: int
    gas_price: str
    nonce: int
    block_number: Optional[int] = None
    timestamp: Optional[str] = None

class PharosBlockchain:
    """Pharos区块链交互类"""
    
    def __init__(self, rpc_url: str = "https://rpc.pharosnetwork.xyz"):
        self.rpc_url = rpc_url
        self.w3 = None
        self._init_web3()
        
    def _init_web3(self):
        """初始化Web3连接"""
        try:
            from web3 import Web3
            from web3.middleware import geth_poa_middleware
            
            self.w3 = Web3(Web3.HTTPProvider(self.rpc_url))
            self.w3.middleware_onion.inject(geth_poa_middleware, layer=0)
            print(f"Connected to Pharos network at {self.rpc_url}")
        except ImportError:
            print("Warning: web3.py not installed. Using mock mode.")
            self.w3 = None
    
    async def get_balance(self, address: str, token: Optional[str] = None) -> Dict[str, Any]:
        """查询账户余额"""
        if self.w3 is None:
            return self._mock_balance(address, token)
        
        try:
            if token is None:
                # 查询原生代币余额
                balance = self.w3.eth.get_balance(address)
                return {
                    "address": address,
                    "balance": str(self.w3.from_wei(balance, 'ether')),
                    "token": "PROS",
                    "usd_value": str(float(self.w3.from_wei(balance, 'ether')) * 5.0),
                    "block_number": self.w3.eth.block_number
                }
            else:
                # 查询ERC20代币余额
                contract = self.w3.eth.contract(
                    address=self.w3.to_checksum_address(token),
                    abi=self._get_erc20_abi()
                )
                balance = contract.functions.balanceOf(
                    self.w3.to_checksum_address(address)
                ).call()
                decimals = contract.functions.decimals().call()
                return {
                    "address": address,
                    "balance": str(balance / (10 ** decimals)),
                    "token": token,
                    "usd_value": "0",
                    "block_number": self.w3.eth.block_number
                }
        except Exception as e:
            return {
                "address": address,
                "balance": "0",
                "token": token or "PROS",
                "usd_value": "0",
                "error": str(e)
            }
    
    async def get_transactions(self, address: str, limit: int = 10) -> Dict[str, Any]:
        """查询交易历史"""
        if self.w3 is None:
            return self._mock_transactions(address, limit)
        
        try:
            # 获取最新区块号
            latest_block = self.w3.eth.block_number
            transactions = []
            
            # 扫描最近的区块获取交易
            for block_num in range(latest_block, max(latest_block - 100, 0), -1):
                if len(transactions) >= limit:
                    break
                    
                block = self.w3.eth.get_block(block_num, full_transactions=True)
                for tx in block.transactions:
                    if (tx['from'] == address or tx['to'] == address):
                        transactions.append({
                            "hash": tx['hash'].hex(),
                            "from": tx['from'],
                            "to": tx['to'],
                            "value": str(self.w3.from_wei(tx['value'], 'ether')),
                            "gas": tx['gas'],
                            "gas_price": str(self.w3.from_wei(tx['gasPrice'], 'gwei')),
                            "nonce": tx['nonce'],
                            "block_number": block_num,
                            "timestamp": block.timestamp
                        })
            
            return {
                "transactions": transactions[:limit],
                "total": len(transactions),
                "address": address
            }
        except Exception as e:
            return {
                "transactions": [],
                "total": 0,
                "address": address,
                "error": str(e)
            }
    
    async def build_transaction(self, to: str, value: str, token: Optional[str] = None) -> Dict[str, Any]:
        """构建交易"""
        if self.w3 is None:
            return self._mock_build_transaction(to, value, token)
        
        try:
            from_addr = self.w3.eth.accounts[0] if self.w3.eth.accounts else None
            if not from_addr:
                return {
                    "error": "No account available for signing"
                }
            
            # 构建交易
            transaction = {
                'to': self.w3.to_checksum_address(to),
                'value': self.w3.to_wei(float(value), 'ether'),
                'gas': 21000,
                'gasPrice': self.w3.eth.gas_price,
                'nonce': self.w3.eth.get_transaction_count(from_addr),
                'chainId': 7070  # Pharos测试网链ID
            }
            
            # 估算Gas
            try:
                gas_estimate = self.w3.eth.estimate_gas(transaction)
                transaction['gas'] = gas_estimate
            except:
                pass
            
            return {
                "transaction": transaction,
                "signing_required": True,
                "from": from_addr,
                "to": to,
                "value": value
            }
        except Exception as e:
            return {
                "error": str(e)
            }
    
    async def send_raw_transaction(self, signed_tx: str) -> Dict[str, Any]:
        """发送签名交易"""
        if self.w3 is None:
            return {"error": "Web3 not connected"}
        
        try:
            tx_hash = self.w3.eth.send_raw_transaction(signed_tx)
            return {
                "tx_hash": tx_hash.hex(),
                "status": "pending"
            }
        except Exception as e:
            return {"error": str(e)}
    
    def _get_erc20_abi(self) -> List[Dict]:
        """获取ERC20标准ABI"""
        return [
            {
                "constant": True,
                "inputs": [{"name": "_owner", "type": "address"}],
                "name": "balanceOf",
                "outputs": [{"name": "balance", "type": "uint256"}],
                "type": "function"
            },
            {
                "constant": True,
                "inputs": [],
                "name": "decimals",
                "outputs": [{"name": "", "type": "uint8"}],
                "type": "function"
            },
            {
                "constant": True,
                "inputs": [],
                "name": "symbol",
                "outputs": [{"name": "", "type": "string"}],
                "type": "function"
            }
        ]
    
    def _mock_balance(self, address: str, token: Optional[str] = None) -> Dict[str, Any]:
        """模拟余额查询（用于测试）"""
        import random
        balance = random.uniform(0, 1000)
        return {
            "address": address,
            "balance": f"{balance:.2f}",
            "token": "PROS" if token is None else token,
            "usd_value": f"{balance * 5:.2f}",
            "mock": True
        }
    
    def _mock_transactions(self, address: str, limit: int) -> Dict[str, Any]:
        """模拟交易历史（用于测试）"""
        import random
        from datetime import datetime, timedelta
        
        transactions = []
        for i in range(min(limit, 5)):
            tx_hash = "0x" + ''.join(random.choices('0123456789abcdef', k=64))
            from_addr = "0x" + ''.join(random.choices('0123456789abcdef', k=40))
            to_addr = "0x" + ''.join(random.choices('0123456789abcdef', k=40))
            value = random.uniform(0, 100)
            timestamp = datetime.now() - timedelta(hours=random.randint(1, 72))
            
            transactions.append({
                "hash": tx_hash,
                "from": from_addr,
                "to": to_addr,
                "value": f"{value:.2f}",
                "gas": 21000,
                "gas_price": "20",
                "nonce": i,
                "block_number": 1000000 - i,
                "timestamp": int(timestamp.timestamp())
            })
        
        return {
            "transactions": transactions,
            "total": len(transactions),
            "address": address,
            "mock": True
        }
    
    def _mock_build_transaction(self, to: str, value: str, token: Optional[str] = None) -> Dict[str, Any]:
        """模拟交易构建（用于测试）"""
        return {
            "transaction": {
                "to": to,
                "value": value,
                "gas": 21000,
                "gas_price": "20",
                "nonce": 123,
                "chain_id": 7070
            },
            "signing_required": True,
            "from": "0x" + ''.join('0' for _ in range(40)),
            "mock": True
        }