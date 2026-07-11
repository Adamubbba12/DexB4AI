"""
engine/score_pipeline.py
DexB4AI Score Pipeline
"""

from engine.score_engine import ScoreEngine


class ScorePipeline:

    def __init__(self):
        self.engine = ScoreEngine()

    def run(self, secured_tokens):

        results = []

        for item in secured_tokens:

            alert = item.get("alert", {})
            security = item.get("security", {})

            buy_count = alert.get("buy_count", 0)
            buyer_count = alert.get("buyer_count", 0)
            total_amount = alert.get("total_amount", 0)

            score = 0

            score += min(buy_count * 2, 30)
            score += min(buyer_count * 10, 20)

            if total_amount >= 1_000_000:
                score += 20
            elif total_amount >= 100_000:
                score += 10

            score += min(
                security.get("security_score", 0) * 0.3,
                30,
            )

            item["wallet_score"] = round(min(score, 100), 2)

            results.append(item)

        return results


if __name__ == "__main__":

    sample = [
        {
            "alert": {
                "buy_count": 16,
                "buyer_count": 2,
                "total_amount": 8108643,
            },
            "security": {
                "security_score": 100,
            },
        }
    ]

    pipeline = ScorePipeline()

    from pprint import pprint

    pprint(pipeline.run(sample))
