"""
wallet/metrics.py
"""

from dataclasses import dataclass


@dataclass
class WalletMetrics:
    roi: float = 0.0
    win_rate: float = 0.0
    rug_rate: float = 0.0
    avg_entry_mc: float = 0.0
    avg_hold_minutes: float = 0.0
    total_trades: int = 0
    profitable_trades: int = 0
