"""
engine/security_engine.py
DexB4AI Security Engine Wrapper
"""

from security.security_engine import SecurityEngine as SecurityCore


class SecurityEngine:

    def __init__(self):
        self.engine = SecurityCore()

    def analyze(self, token):
        """
        Returns a dictionary for pipeline compatibility.
        """

        if isinstance(token, dict):
            liquidity = token.get("liquidity_usd", 0)
            market_cap = token.get("market_cap", 0)
            volume24h = token.get("volume_24h", 0)
        else:
            liquidity = getattr(token, "liquidity", 0)
            market_cap = getattr(token, "market_cap", 0)
            volume24h = getattr(token, "volume24h", 0)

        result = self.engine.evaluate(
            liquidity=liquidity,
            market_cap=market_cap,
            volume24h=volume24h,
        )

        return {
            "safe": result.contract_safe,
            "security_score": result.security_score,
            "honeypot": result.honeypot,
            "rug_risk": result.rug_risk,
        }

    # Backward compatibility
    def evaluate_token(self, token):
        return self.analyze(token)


if __name__ == "__main__":

    sample = {
        "liquidity_usd": 2500,
        "market_cap": 15000,
        "volume_24h": 1200,
    }

    from pprint import pprint

    pprint(SecurityEngine().analyze(sample))
