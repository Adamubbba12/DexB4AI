"""
core/models.py
DexB4AI Core Models
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class WalletModel:
    address: str
    score: float = 0.0
    roi: float = 0.0
    win_rate: float = 0.0
    rug_rate: float = 0.0


@dataclass
class TokenModel:
    mint: str
    name: str = "Unknown"
    symbol: str = "Unknown"

    dex: str = ""
    chain: str = ""
    pair: str = ""

    price_usd: float | str = 0
    market_cap: float = 0
    liquidity: float = 0
    volume24h: float = 0
    fdv: float = 0

    wallet_score: float = 0
    prepump_score: float = 0
    security_score: float = 0

    buyers: List[str] = field(default_factory=list)


@dataclass
class AlertModel:
    token: TokenModel
    level: str = "INFO"
    message: str = ""
