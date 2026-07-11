"""
security/security_engine.py
DexB4AI Security Engine
"""

from dataclasses import dataclass


@dataclass
class SecurityResult:
    security_score: float
    contract_safe: bool
    honeypot: bool
    rug_risk: bool


class SecurityEngine:

    def evaluate(
        self,
        liquidity: float,
        market_cap: float,
        volume24h: float,
    ) -> SecurityResult:

        score = 100.0

        if liquidity < 1000:
            score -= 30

        if market_cap < 1000:
            score -= 20

        if volume24h < 100:
            score -= 10

        contract_safe = score >= 70

        return SecurityResult(
            security_score=max(score, 0),
            contract_safe=contract_safe,
            honeypot=False,
            rug_risk=score < 50,
        )


if __name__ == "__main__":

    engine = SecurityEngine()

    result = engine.evaluate(
        liquidity=2500,
        market_cap=15000,
        volume24h=1200,
    )

    print(result)
