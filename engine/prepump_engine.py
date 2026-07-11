"""
engine/prepump_engine.py
DexB4AI PrePump Engine
"""

from config.settings import (
    MIN_WALLET_SCORE,
    MIN_SECURITY_SCORE,
    PREPUMP_ALERT_SCORE,
    MIN_BUYER_CLUSTER,
)


class PrePumpEngine:

    def __init__(self):
        self.min_wallet_score = MIN_WALLET_SCORE
        self.min_security_score = MIN_SECURITY_SCORE
        self.alert_score = PREPUMP_ALERT_SCORE
        self.min_buyer_cluster = MIN_BUYER_CLUSTER

    def evaluate(
        self,
        buyer_count: int,
        wallet_score: float,
        liquidity_ok=True,
        contract_safe=True,
        security_score=0,
    ):

        reasons = []
        score = 0

        # Wallet score (max 40)
        score += min(wallet_score * 0.4, 40)

        if wallet_score >= self.min_wallet_score:
            reasons.append("high_wallet_score")

        # Buyer cluster (max 20)
        score += min(buyer_count * 5, 20)

        if buyer_count >= self.min_buyer_cluster:
            reasons.append("wallet_cluster")

        # Security (max 30)
        score += min(security_score * 0.3, 30)

        if security_score >= self.min_security_score:
            reasons.append("high_security")

        # Liquidity
        if liquidity_ok:
            score += 5
            reasons.append("liquidity_ok")

        # Contract
        if contract_safe:
            score += 5
            reasons.append("contract_safe")

        score = round(min(score, 100), 2)

        return {
            "prepump_score": score,
            "alert": score >= self.alert_score,
            "reasons": reasons,
        }


if __name__ == "__main__":
    engine = PrePumpEngine()

    print(
        engine.evaluate(
            buyer_count=2,
            wallet_score=100,
            security_score=100,
            liquidity_ok=True,
            contract_safe=True,
        )
    )
