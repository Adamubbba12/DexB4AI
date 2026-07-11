"""
engine/prepump_pipeline.py
DexB4AI PrePump Pipeline
"""

from engine.prepump_engine import PrePumpEngine


class PrePumpPipeline:

    def __init__(self):
        self.engine = PrePumpEngine()

    def run(self, scored_tokens):

        results = []

        for item in scored_tokens:

            token = item.get("token", {})
            security = item.get("security", {})
            wallet_score = item.get("wallet_score", 0)
            buyer_count = item.get("alert", {}).get("buyer_count", 0)

            prepump = self.engine.evaluate(
                buyer_count=buyer_count,
                wallet_score=wallet_score,
                security_score=security.get("security_score", 0),
                liquidity_ok=token.get("liquidity_usd", 0) > 1000,
                contract_safe=security.get("safe", False),
            )

            item["prepump"] = prepump

            results.append(item)

        return results


if __name__ == "__main__":

    sample = [
        {
            "alert": {
                "buyer_count": 2,
            },
            "token": {
                "liquidity_usd": 5000,
            },
            "security": {
                "safe": True,
                "security_score": 100,
            },
            "wallet_score": 96,
        }
    ]

    pipeline = PrePumpPipeline()

    from pprint import pprint

    pprint(pipeline.run(sample))
