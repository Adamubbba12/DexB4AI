"""
engine/security_pipeline.py
DexB4AI Security Pipeline
"""

from engine.security_engine import SecurityEngine


class SecurityPipeline:

    def __init__(self):
        self.engine = SecurityEngine()

    def run(self, analyzed_tokens):

        results = []

        for item in analyzed_tokens:

            token = item.get("token", {})

            security = self.engine.analyze(token)

            item["security"] = security

            results.append(item)

        return results


if __name__ == "__main__":

    sample = [
        {
            "token": {
                "liquidity_usd": 2832.32,
                "volume_24h": 11.6,
                "market_cap": 1454,
            }
        }
    ]

    pipeline = SecurityPipeline()

    print(pipeline.run(sample))
