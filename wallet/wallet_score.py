"""
wallet/wallet_score.py
DexB4AI Wallet Scoring
"""

from dataclasses import dataclass

@dataclass
class WalletMetrics:
    roi: float = 0.0
    win_rate: float = 0.0
    rug_rate: float = 0.0
    avg_entry_mc: float = 0.0
    avg_hold_minutes: float = 0.0

class WalletScore:
    def score(self, metrics: WalletMetrics) -> float:
        score = 50.0

        score += min(metrics.roi / 20.0, 20.0)
        score += min(metrics.win_rate * 0.30, 30.0)
        score -= min(metrics.rug_rate * 0.50, 25.0)

        if 2000 <= metrics.avg_entry_mc <= 20000:
            score += 15.0
        elif metrics.avg_entry_mc > 100000:
            score -= 10.0

        if 5 <= metrics.avg_hold_minutes <= 180:
            score += 10.0

        return max(0.0, min(100.0, round(score, 2)))

if __name__ == "__main__":
    ws = WalletScore()
    sample = WalletMetrics(
        roi=320,
        win_rate=88,
        rug_rate=2,
        avg_entry_mc=12000,
        avg_hold_minutes=45,
    )
    print("Wallet Score:", ws.score(sample))
